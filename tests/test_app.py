import os
import tempfile
import pytest
from app.app import app


@pytest.fixture
def client(monkeypatch):
    """Create a test client backed by an isolated temporary SQLite database."""
    fd, temp_db = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    monkeypatch.setattr("app.app.DB_PATH", temp_db)
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client
    if os.path.exists(temp_db):
        os.remove(temp_db)


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_crud_student(client):
    # Create
    res = client.post(
        "/students",
        json={
            "roll_no": "CS101",
            "name": "Aarav Sharma",
            "department": "CSE",
            "email": "aarav@example.com",
        },
    )
    assert res.status_code == 201
    student_id = res.get_json()["id"]

    # Read
    res = client.get("/students")
    assert res.status_code == 200
    students = res.get_json()
    assert len(students) == 1
    assert students[0]["roll_no"] == "CS101"

    # Update
    res = client.put(f"/students/{student_id}", json={"department": "AI & DS"})
    assert res.status_code == 200

    # Delete
    res = client.delete(f"/students/{student_id}")
    assert res.status_code == 200


def test_duplicate_roll_no(client):
    payload = {
        "roll_no": "CS102",
        "name": "Priya Verma",
        "department": "ECE",
        "email": "priya@example.com",
    }
    assert client.post("/students", json=payload).status_code == 201
    assert client.post("/students", json=payload).status_code == 409
