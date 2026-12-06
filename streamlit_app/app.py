import html
import os
import re
import sqlite3
from pathlib import Path

import streamlit as st


APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent if APP_DIR.name == "streamlit_app" else APP_DIR
DB_PATH = Path(
    os.environ.get("STUDENT_DB_PATH", str(PROJECT_ROOT / "students.db"))
).expanduser()

DEPARTMENTS = (
    "Computer Science",
    "Data Science",
    "Electronics & Communication",
    "Information Technology",
    "Mechanical Engineering",
    "Business Administration",
)

DEMO_STUDENTS = (
    ("CS2025001", "Aarav Sharma", "Computer Science", "aarav.sharma@example.edu"),
    ("DS2025002", "Ananya Iyer", "Data Science", "ananya.iyer@example.edu"),
    ("EC2025003", "Vihaan Patel", "Electronics & Communication", "vihaan.patel@example.edu"),
    ("IT2025004", "Diya Nair", "Information Technology", "diya.nair@example.edu"),
    ("ME2025005", "Arjun Mehta", "Mechanical Engineering", "arjun.mehta@example.edu"),
    ("BA2025006", "Saanvi Rao", "Business Administration", "saanvi.rao@example.edu"),
    ("CS2025007", "Ishaan Kapoor", "Computer Science", "ishaan.kapoor@example.edu"),
    ("DS2025008", "Myra Desai", "Data Science", "myra.desai@example.edu"),
    ("EC2025009", "Kabir Joshi", "Electronics & Communication", "kabir.joshi@example.edu"),
    ("IT2025010", "Aditi Menon", "Information Technology", "aditi.menon@example.edu"),
    ("ME2025011", "Reyansh Shah", "Mechanical Engineering", "reyansh.shah@example.edu"),
    ("CS2025012", "Tara Kulkarni", "Computer Science", "tara.kulkarni@example.edu"),
)

st.set_page_config(
    page_title="Campus | Student Management",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      :root { --ink: #17233c; --muted: #78839a; --line: #e8ecf3; --blue: #4667e8; }
      html, body, [class*="css"] { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }
      .stApp { background: #f6f8fc; color: var(--ink); }
      [data-testid="stAppViewContainer"] > .main { background: #f6f8fc; }
      [data-testid="stHeader"] { background: rgba(246,248,252,.92); }
      [data-testid="stSidebar"] { background: #17233c; }
      [data-testid="stSidebar"] * { color: #eaf0ff; }
      [data-testid="stSidebar"] [data-testid="stRadio"] label { color: #eaf0ff; }
      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #aeb9d1; }
      [data-testid="stSidebar"] hr { border-color: #34415d; }
      .block-container { max-width: 1440px; padding-top: 2rem; padding-bottom: 2.5rem; }
      .brand { display: flex; align-items: center; gap: 11px; margin: 4px 0 30px; }
      .brand-mark { width: 38px; height: 38px; border-radius: 12px; display: grid;
        place-items: center; background: #5677f5; color: white; font-size: 19px; }
      .brand-name { color: white; font: 800 17px 'Segoe UI', sans-serif; letter-spacing: -.4px; }
      .brand-caption { color: #9eabc5; font-size: 10px; letter-spacing: 1.5px; margin-top: 2px; }
      .page-eyebrow { color: #61708c; font-size: 11px; font-weight: 700;
        letter-spacing: 1.35px; text-transform: uppercase; margin-bottom: 7px; }
      .page-title { color: #17233c; font: 800 29px 'Segoe UI', sans-serif;
        letter-spacing: -.8px; margin: 0 0 5px; }
      .page-subtitle { color: #78839a; font-size: 14px; margin: 0 0 23px; }
      .metric-card, .panel { background: white; border: 1px solid var(--line);
        border-radius: 15px; padding: 20px 21px; }
      .metric-label { color: #78839a; font-size: 12px; font-weight: 600; }
      .metric-value { color: #17233c; font: 800 29px 'Segoe UI', sans-serif;
        letter-spacing: -.6px; margin: 9px 0 4px; }
      .metric-note { color: #929cb0; font-size: 11px; }
      .panel-title { color: #17233c; font: 700 16px 'Segoe UI', sans-serif; margin: 0 0 4px; }
      .panel-note { color: #929cb0; font-size: 12px; margin: 0 0 19px; }
      .bar-row { display: flex; align-items: center; gap: 12px; margin: 14px 0; }
      .bar-name { color: #58647c; font-size: 12px; width: 165px; }
      .bar-track { background: #eef1f7; border-radius: 20px; flex: 1; height: 8px; }
      .bar-fill { background: linear-gradient(90deg, #5877f0, #8ca0ff);
        border-radius: 20px; height: 8px; }
      .bar-count { color: #25314c; font-size: 12px; font-weight: 700; width: 22px; text-align: right; }
      .empty-state { color: #78839a; background: white; border: 1px dashed #d8deea;
        border-radius: 12px; padding: 25px; text-align: center; }
      .footer-note { color: #9ba5b6; font-size: 11px; text-align: center; margin-top: 28px; }
      div[data-testid="stMetric"] { background: white; border: 1px solid var(--line);
        border-radius: 15px; padding: 18px 20px; }
      div[data-testid="stMetricLabel"] { color: #78839a; }
      div[data-testid="stMetricValue"] { color: #17233c; font-family: 'Segoe UI', sans-serif; }
      .stButton > button, .stFormSubmitButton > button {
        border-radius: 9px; font-weight: 600; min-height: 42px;
      }
      @media (max-width: 700px) {
        .block-container { padding: 1.2rem 1rem 2rem; }
        .page-title { font-size: 24px; }
        .bar-name { width: 115px; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH, timeout=10)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()
    try:
        connection.execute(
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
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS app_metadata (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
            """
        )
        seed_status = connection.execute(
            "SELECT value FROM app_metadata WHERE key = 'demo_seeded'"
        ).fetchone()
        if seed_status is None:
            student_count = connection.execute(
                "SELECT COUNT(*) FROM students"
            ).fetchone()[0]
            if student_count == 0:
                connection.executemany(
                    """
                    INSERT INTO students (roll_no, name, department, email)
                    VALUES (?, ?, ?, ?)
                    """,
                    DEMO_STUDENTS,
                )
            connection.execute(
                "INSERT INTO app_metadata (key, value) VALUES ('demo_seeded', 'true')"
            )
        connection.commit()
    finally:
        connection.close()


def get_students():
    connection = get_connection()
    try:
        rows = connection.execute(
            """
            SELECT id, roll_no, name, department, email
            FROM students
            ORDER BY name COLLATE NOCASE
            """
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        connection.close()


def add_student(roll_no, name, department, email):
    connection = get_connection()
    try:
        with connection:
            connection.execute(
                """
                INSERT INTO students (roll_no, name, department, email)
                VALUES (?, ?, ?, ?)
                """,
                (roll_no, name, department, email),
            )
    finally:
        connection.close()


def update_student(student_id, roll_no, name, department, email):
    connection = get_connection()
    try:
        with connection:
            cursor = connection.execute(
                """
                UPDATE students
                SET roll_no = ?, name = ?, department = ?, email = ?
                WHERE id = ?
                """,
                (roll_no, name, department, email, student_id),
            )
            return cursor.rowcount > 0
    finally:
        connection.close()


def delete_student(student_id):
    connection = get_connection()
    try:
        with connection:
            cursor = connection.execute(
                "DELETE FROM students WHERE id = ?", (student_id,)
            )
            return cursor.rowcount > 0
    finally:
        connection.close()


def valid_student(roll_no, name, department, email):
    if not all(value.strip() for value in (roll_no, name, department, email)):
        return "Please complete all four fields."
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
        return "Enter a valid email address."
    return None


def page_heading(eyebrow, title, subtitle):
    st.markdown(
        f"""
        <div class="page-eyebrow">{html.escape(eyebrow)}</div>
        <div class="page-title">{html.escape(title)}</div>
        <div class="page-subtitle">{html.escape(subtitle)}</div>
        """,
        unsafe_allow_html=True,
    )


def show_overview(students):
    page_heading(
        "Campus workspace  /  Overview",
        "Welcome back, Admin",
        "A clear view of your student community and academic programs.",
    )

    departments = {}
    for student in students:
        department = student["department"]
        departments[department] = departments.get(department, 0) + 1
    active_departments = len(departments)
    complete_profiles = sum(
        all(student[field].strip() for field in ("roll_no", "name", "department", "email"))
        for student in students
    )
    completion_rate = round(complete_profiles / len(students) * 100) if students else 0
    average_per_department = (
        f"{len(students) / active_departments:.1f}" if active_departments else "—"
    )
    metrics = (
        ("Total students", len(students), "Across all programs"),
        ("Departments", active_departments, "Active academic programs"),
        ("Avg. per department", average_per_department, "Across active programs"),
        ("Profiles complete", f"{completion_rate}%", "Required details on file"),
    )
    metric_columns = st.columns(4)
    for column, (label, value, note) in zip(metric_columns, metrics):
        with column:
            st.markdown(
                f"""
                <div class="metric-card">
                  <div class="metric-label">{html.escape(label)}</div>
                  <div class="metric-value">{html.escape(str(value))}</div>
                  <div class="metric-note">{html.escape(note)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")
    left, right = st.columns([1.2, 0.8], gap="medium")
    with left:
        st.markdown(
            """
            <div class="panel">
              <div class="panel-title">Students by department</div>
              <div class="panel-note">A snapshot of the current enrollment mix</div>
            """,
            unsafe_allow_html=True,
        )
        if departments:
            highest_count = max(departments.values())
            for name, count in sorted(
                departments.items(), key=lambda item: (-item[1], item[0].casefold())
            ):
                width = max(6, round(count / highest_count * 100))
                st.markdown(
                    f"""
                    <div class="bar-row">
                      <div class="bar-name">{html.escape(name)}</div>
                      <div class="bar-track">
                        <div class="bar-fill" style="width:{width}%"></div>
                      </div>
                      <div class="bar-count">{count}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.markdown(
                '<div class="empty-state">No student records yet.</div>',
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown(
            """
            <div class="panel">
              <div class="panel-title">Recently added</div>
              <div class="panel-note">The latest student records in your directory</div>
            """,
            unsafe_allow_html=True,
        )
        if students:
            recent = sorted(students, key=lambda student: student["id"], reverse=True)[:5]
            for student in recent:
                st.markdown(
                    f"""
                    <div style="display:flex;align-items:center;gap:11px;padding:10px 0;
                      border-bottom:1px solid #f0f2f7">
                      <div style="width:35px;height:35px;border-radius:11px;background:#edf1ff;
                        color:#4968df;display:grid;place-items:center;font-weight:700;font-size:12px">
                        {html.escape(student["name"][:1].upper())}
                      </div>
                      <div style="flex:1;min-width:0">
                        <div style="font-size:12px;font-weight:700;color:#25314c">
                          {html.escape(student["name"])}
                        </div>
                        <div style="font-size:10px;color:#929cb0;margin-top:3px">
                          {html.escape(student["department"])}
                        </div>
                      </div>
                      <div style="font-size:10px;color:#76829a">{html.escape(student["roll_no"])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.markdown(
                '<div class="empty-state">No student records yet.</div>',
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        '<div class="footer-note">Campus student management · '
        'Your records are stored in SQLite.</div>',
        unsafe_allow_html=True,
    )


def show_directory(students):
    page_heading(
        "Campus workspace  /  Directory",
        "Student directory",
        "Search, review, update, and manage student records.",
    )
    search_column, department_column = st.columns([1.5, 1])
    with search_column:
        search_text = st.text_input(
            "Search students",
            placeholder="Search by name, roll number, or email",
        ).strip().casefold()
    with department_column:
        department_options = ["All departments"] + sorted(
            {student["department"] for student in students}, key=str.casefold
        )
        selected_department = st.selectbox("Department", department_options)

    filtered_students = [
        student
        for student in students
        if (
            not search_text
            or search_text
            in " ".join(
                (
                    student["name"],
                    student["roll_no"],
                    student["email"],
                    student["department"],
                )
            ).casefold()
        )
        and (
            selected_department == "All departments"
            or student["department"] == selected_department
        )
    ]
    st.caption(f"{len(filtered_students)} students")
    if filtered_students:
        st.dataframe(
            filtered_students,
            column_order=("roll_no", "name", "department", "email"),
            column_config={
                "roll_no": st.column_config.TextColumn("Roll number", width="small"),
                "name": st.column_config.TextColumn("Student name", width="medium"),
                "department": st.column_config.TextColumn("Department", width="medium"),
                "email": st.column_config.TextColumn("Email address", width="large"),
                "id": None,
            },
            hide_index=True,
            width="stretch",
        )
    else:
        st.markdown(
            '<div class="empty-state">No students match those filters. Try another search.</div>',
            unsafe_allow_html=True,
        )

    if not filtered_students:
        return

    with st.expander("Edit or remove a student"):
        student_by_roll = {student["roll_no"]: student for student in filtered_students}
        selected_roll = st.selectbox(
            "Select a student",
            options=list(student_by_roll),
            format_func=lambda roll: (
                f"{student_by_roll[roll]['name']} · {roll}"
            ),
        )
        selected_student = student_by_roll[selected_roll]
        with st.form("edit_student_form"):
            first_column, second_column = st.columns(2)
            with first_column:
                name = st.text_input("Full name", value=selected_student["name"])
                department = st.text_input(
                    "Department", value=selected_student["department"]
                )
            with second_column:
                roll_no = st.text_input(
                    "Roll number", value=selected_student["roll_no"]
                )
                email = st.text_input(
                    "Email address", value=selected_student["email"]
                )
            save_changes = st.form_submit_button(
                "Save changes", type="primary", use_container_width=True
            )
        if save_changes:
            error = valid_student(roll_no, name, department, email)
            if error:
                st.error(error)
            else:
                try:
                    updated = update_student(
                        selected_student["id"],
                        roll_no.strip(),
                        name.strip(),
                        department.strip(),
                        email.strip(),
                    )
                except sqlite3.IntegrityError:
                    st.error("That roll number is already assigned to another student.")
                else:
                    if updated:
                        st.success("Student details updated.")
                        st.rerun()
                    else:
                        st.error("This student record no longer exists. Refresh and try again.")

        with st.form("delete_student_form"):
            confirm_delete = st.checkbox(
                f"Confirm removal of {selected_student['name']}"
            )
            delete_clicked = st.form_submit_button(
                "Remove student", type="secondary", use_container_width=True
            )
        if delete_clicked:
            if not confirm_delete:
                st.warning("Confirm the removal before continuing.")
            elif delete_student(selected_student["id"]):
                st.success("Student removed from the directory.")
                st.rerun()
            else:
                st.error("This student record no longer exists. Refresh and try again.")


def show_add_student(students):
    page_heading(
        "Campus workspace  /  Enrollment",
        "Add a student",
        "Create a student profile and add it to the campus directory.",
    )
    st.markdown(
        '<div class="panel-title">Student information</div>'
        '<div class="panel-note">All fields are required. The roll number must be unique.</div>',
        unsafe_allow_html=True,
    )
    with st.form("add_student_form", clear_on_submit=True):
        first_column, second_column = st.columns(2)
        with first_column:
            name = st.text_input("Full name", placeholder="e.g. Maya Chen")
            roll_no = st.text_input("Roll number", placeholder="e.g. CS2025042")
        with second_column:
            department = st.text_input(
                "Department", placeholder="e.g. Computer Science"
            )
            email = st.text_input(
                "Email address", placeholder="e.g. maya.chen@example.edu"
            )
        submitted = st.form_submit_button(
            "Add student to directory", type="primary", use_container_width=True
        )

    if submitted:
        error = valid_student(roll_no, name, department, email)
        if error:
            st.error(error)
        else:
            try:
                add_student(
                    roll_no.strip(),
                    name.strip(),
                    department.strip(),
                    email.strip(),
                )
            except sqlite3.IntegrityError:
                st.error("That roll number is already in use. Please enter a unique one.")
            else:
                st.success(f"{name.strip()} has been added to the student directory.")
                st.rerun()

    st.caption(f"{len(students)} student records currently in the directory.")


initialize_database()
students = get_students()

with st.sidebar:
    st.markdown(
        """
        <div class="brand">
          <div class="brand-mark">✦</div>
          <div>
            <div class="brand-name">campus</div>
            <div class="brand-caption">STUDENT MANAGEMENT</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption("WORKSPACE")
    page = st.radio(
        "Navigation",
        ("Overview", "Student directory", "Add student"),
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("STUDENT WORKSPACE")
    st.markdown(
        f"**{len(students)}** students · **{len({s['department'] for s in students})}** departments"
    )

if page == "Overview":
    show_overview(students)
elif page == "Student directory":
    show_directory(students)
else:
    show_add_student(students)
