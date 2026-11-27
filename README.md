# Student Management System

**Created by Tanisa Naskar**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A small REST API for managing student records, built with FastAPI, SQLModel, and SQLite. The API provides create, list, read, replace, partial update, and delete operations.

## Requirements

- Python 3.10 or newer

## Run locally

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

The database is created as `student_DB.db` in the project directory on first startup. Set `STUDENT_DATABASE_URL` to use another SQLAlchemy database URL.

## API

Interactive documentation is available at `/docs`; the alternate documentation is at `/redoc`.

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | Check that the API is running |
| `POST` | `/students` | Create a student |
| `GET` | `/students` | List students (`skip` and `limit` pagination) |
| `GET` | `/students/{student_id}` | Get one student |
| `PUT` | `/students/{student_id}` | Replace all student fields |
| `PATCH` | `/students/{student_id}` | Update one or more student fields |
| `DELETE` | `/students/{student_id}` | Delete a student |

Student names and courses must contain 1–100 characters. Ages must be between 1 and 149. The list endpoint accepts a non-negative `skip` and a `limit` from 1 to 500.

## Example

```json
{
  "name": "Asha Roy",
  "age": 20,
  "course": "Computer Science"
}
```

## License

This project is licensed under the [MIT License](LICENSE).
