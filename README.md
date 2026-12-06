# Student Management System (DevOps Project — Git & GitHub)

A CRUD web application and REST API built with **Python (Flask + SQLite)** to demonstrate core **DevOps** practices using **Git**, **GitHub**, **GitHub Actions CI**, **Pytest**, **Flake8**, and **Docker**.

## Tech Stack
- **Backend:** Python 3, Flask, SQLite
- **Testing & Linting:** `pytest`, `flake8`
- **Version Control & Collaboration:** Git, GitHub (Branches, Pull Requests, Issues, Releases)
- **CI/CD:** GitHub Actions (`.github/workflows/ci.yml`)
- **Containerization:** Docker (`Dockerfile`)

## Local Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run the Application
```bash
PYTHONPATH=. python -m app.app
```
Open `http://127.0.0.1:5000` in your browser.

### Run the Streamlit Dashboard
```bash
python3 -m pip install -r streamlit_app/requirements.txt
streamlit run streamlit_app/app.py
```
The dashboard shares the project's `students.db` database by default. See
[streamlit_app/README.md](streamlit_app/README.md) for deployment instructions
using Streamlit Community Cloud.
Try the [public Streamlit dashboard](https://student-management-app-fncymjvuvbknqhvbyjhqlt.streamlit.app/).

### Run Linter & Tests
```bash
flake8 app tests --max-line-length=100
PYTHONPATH=. pytest -v
```

## Git & GitHub Workflow
1. `git checkout -b develop`
2. `git checkout -b feature/student-search develop`
3. Make changes, run tests, commit, and push: `git push -u origin feature/student-search`
4. Open a Pull Request on GitHub into `develop` (triggers GitHub Actions CI).
5. Merge into `main` and create a release tag: `git tag -a v1.0.0 -m "Release v1.0.0"`.
