import os
import sqlite3
from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)
DB_PATH = os.environ.get("DB_PATH", "students.db")


def get_db():
    """Return a SQLite connection with dict-like row access."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the students table if it does not already exist."""
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roll_no TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                email TEXT NOT NULL
            )
            """
        )


HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
  <title>Student Management System</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 780px; margin: 40px auto; padding: 0 16px; }
    table { border-collapse: collapse; width: 100%; margin-top: 16px; }
    th, td { border: 1px solid #ddd; padding: 10px; text-align: left; }
    th { background-color: #f4f6f8; }
    code { background: #f4f4f4; padding: 2px 5px; border-radius: 4px; }
  </style>
</head>
<body>
  <h2>Student Management System</h2>
  <p>REST API Endpoints:
    <code>GET /students</code>,
    <code>POST /students</code>,
    <code>PUT /students/&lt;id&gt;</code>,
    <code>DELETE /students/&lt;id&gt;</code>
  </p>
  <table>
    <tr><th>ID</th><th>Roll No</th><th>Name</th><th>Department</th><th>Email</th></tr>
    {% for s in students %}
    <tr>
      <td>{{ s['id'] }}</td>
      <td>{{ s['roll_no'] }}</td>
      <td>{{ s['name'] }}</td>
      <td>{{ s['department'] }}</td>
      <td>{{ s['email'] }}</td>
    </tr>
    {% else %}
    <tr><td colspan="5">No students found. Add one via <code>POST /students</code>.</td></tr>
    {% endfor %}
  </table>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():
    """Render a simple HTML table of all students."""
    init_db()
    with get_db() as conn:
        students = conn.execute("SELECT * FROM students").fetchall()
    return render_template_string(HTML_PAGE, students=students)


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint for CI and container readiness."""
    return jsonify({"status": "ok"}), 200


@app.route("/students", methods=["GET"])
def list_students():
    """List all students as JSON."""
    init_db()
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM students").fetchall()
    return jsonify([dict(r) for r in rows]), 200


@app.route("/students", methods=["POST"])
def add_student():
    """Create a new student record."""
    init_db()
    data = request.get_json() or {}
    required = ["roll_no", "name", "department", "email"]
    if not all(k in data and data[k] for k in required):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        with get_db() as conn:
            cur = conn.execute(
                "INSERT INTO students (roll_no, name, department, email) VALUES (?, ?, ?, ?)",
                (data["roll_no"], data["name"], data["department"], data["email"]),
            )
            student_id = cur.lastrowid
        return jsonify({"id": student_id, **data}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Roll number already exists"}), 409


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """Update an existing student record by ID."""
    init_db()
    data = request.get_json() or {}
    with get_db() as conn:
        existing = conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()
        if not existing:
            return jsonify({"error": "Student not found"}), 404
        conn.execute(
            """
            UPDATE students
            SET roll_no = ?, name = ?, department = ?, email = ?
            WHERE id = ?
            """,
            (
                data.get("roll_no", existing["roll_no"]),
                data.get("name", existing["name"]),
                data.get("department", existing["department"]),
                data.get("email", existing["email"]),
                student_id,
            ),
        )
    return jsonify({"message": "Student updated"}), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """Delete a student record by ID."""
    init_db()
    with get_db() as conn:
        cur = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
        if cur.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404
    return jsonify({"message": "Student deleted"}), 200


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
