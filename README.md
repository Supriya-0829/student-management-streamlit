# Campus Student Management

A public Streamlit dashboard for student records, with an overview, department summary, searchable directory, and add/edit/delete forms.

## Live app

[Open Campus Student Management](https://student-management-app-fncymjvuvbknqhvbyjhqlt.streamlit.app/)

## Run locally

```bash
python3 -m pip install -r streamlit_app/requirements.txt
streamlit run streamlit_app/app.py
```

The app stores records in a local SQLite database. Demo records are inserted once when the database is first initialized without students.

## Deploy on Streamlit Community Cloud

1. Select **Create app** and connect this public repository.
2. Set the main file to `streamlit_app/app.py`.
3. Deploy. The app's `requirements.txt` is next to its entry point.

SQLite data on Community Cloud is not durable across restarts. Use a hosted database for persistent production records.
