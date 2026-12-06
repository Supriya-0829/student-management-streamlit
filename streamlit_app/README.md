# Campus Student Management

A Streamlit dashboard for the Student Management System. It includes a
student overview, department summary, searchable directory, and forms to add,
edit, and remove student records.

## Live app

Open the public [Campus Student Management dashboard](https://student-management-app-fncymjvuvbknqhvbyjhqlt.streamlit.app/).

## Run locally

From the complete project repository:

```bash
python3 -m pip install -r streamlit_app/requirements.txt
streamlit run streamlit_app/app.py
```

The dashboard uses a `students.db` SQLite file in the project root. In the
complete project, that lets it share records with the Flask application. Set
`STUDENT_DB_PATH` to use a different database file. Demo records are inserted
once when the database is first initialized without students.

If this folder is the root of a standalone checkout, run:

```bash
python3 -m pip install -r requirements.txt
streamlit run app.py
```

## Deploy with Streamlit Community Cloud

1. Publish the contents of this folder to a public GitHub repository.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), select **Create app**
   and connect the GitHub repository and branch.
3. Set the app's main file to `app.py`. Keep `requirements.txt` beside it so
   the required Streamlit dependency is detected.
4. Deploy the app.

The local SQLite database is suitable for a demo, but its data is not durable
across Streamlit Community Cloud restarts. For persistent production data,
configure `STUDENT_DB_PATH` to point to a durable database service or replace
SQLite with a hosted database.
