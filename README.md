# Sticky Notes Application

A Django web application for creating, viewing, editing and deleting personal sticky notes.

## 1. Requirements

- Python 3.10 or later
- Django 6.1.4
- SQLite

## 2. Installation and Setup

Open PowerShell in the root submission directory.

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r .\requirements.txt
```

Apply database migrations:

```powershell
python .\sticky_notes\manage.py migrate
```

Start the development server:

```powershell
python .\sticky_notes\manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## 3. Application Features

- Create sticky notes.
- View all notes.
- View individual note details.
- Edit existing notes.
- Delete notes with confirmation.
- Validate submitted form data.
- Display an empty-state message when no notes exist.

## 4. Automated Testing

Run the automated tests:

```powershell
python .\sticky_notes\manage.py test notes
```

The test suite contains 26 tests covering models, forms, views, CRUD operations, validation, timestamps, missing records and URL resolution.

All 26 automated tests passed during verification on 15 December 2026.

## 5. Manual Testing

See `MANUAL_TEST_REPORT.md`.

Four manual scenarios were completed successfully:
- Homepage empty state.
- Creating a note.
- Viewing note details.
- Editing a note.

Deletion and invalid-form scenarios were not manually tested.

## 6. Project Structure

- `sticky_notes/`: Django project and application.
- `diagrams/`: Class, sequence and use-case diagrams in Mermaid and PNG formats.
- `MANUAL_TEST_REPORT.md`: Manual testing results.
- `TEST_EXECUTION_STATUS.txt`: Automated test execution results.
- `requirements.txt`: Python dependencies.
- `SUBMISSION_NOTES.txt`: Submission information.

## 7. Additional Notes

The virtual environment is excluded from the submission.

SQLite database files are generated locally through Django migrations.

Do not include `.venv/`, Python cache files or unnecessary local environment files.