# Sticky Notes Application

A simple web application for creating, viewing, editing, and deleting sticky
notes, built with the [Django](https://www.djangoproject.com/) web framework.

## Features

- **Create** a new note with a title and content.
- **List** all existing notes on a single page.
- **View** the full details of an individual note.
- **Edit** the title and content of an existing note.
- **Delete** a note.

All notes are stored in a SQLite database via Django's ORM, and the interface
is styled with a small custom stylesheet.

## Tech stack

- Python 3
- Django 6.0
- SQLite (default development database)
- HTML templates + CSS

## Getting started

These steps take you from a fresh clone to a running site.

### 1. Install the requirements

The only runtime dependency is Django. From the repository root:

```bash
python -m venv venv
# Windows (PowerShell)
venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate

pip install "django==6.0.*"
```

### 2. Apply the database migrations

Move into the Django project directory (the one containing `manage.py`) and
create the SQLite database:

```bash
cd sticky_notes
python manage.py migrate
```

This creates a fresh `db.sqlite3` file. The database is **not** committed to the
repository, so every new clone starts with an empty notes table.

### 3. Run the development server

```bash
python manage.py runserver
```

Then open <http://127.0.0.1:8000/> in your browser. The note list, create,
edit, and delete pages are all reachable from there.

## Logging in / default credentials

This is the part reviewers most often ask about, so to be explicit:

- **The sticky-notes pages require no login.** Creating, viewing, editing, and
  deleting notes (every URL under `/`) is open to anyone who can reach the
  site. There is no username or password to enter.
- **The only login screen is the Django admin** at
  <http://127.0.0.1:8000/admin/>.

Because the database is generated locally by `migrate` and is never committed,
**there are no pre-loaded accounts and no default credentials to share.** You
create your own admin account once, with the command below, and the password
you type becomes your login:

```bash
python manage.py createsuperuser
```

Django will prompt for a username, email (optional), and password. After that,
sign in at `/admin/` with the credentials you just chose.

> Note: the `Note` model is not currently registered in `notes/admin.py`, so the
> admin site is used for Django's built-in user/auth management rather than for
> editing notes. Notes are managed through the application pages described above.

## Project structure

```
sticky_notes/                 # Django project root (contains manage.py)
├── manage.py                 # Django command-line utility
├── sticky_notes/             # Project configuration package
│   ├── __init__.py           # Marks the directory as a Python package
│   ├── settings.py           # Project settings (apps, DB, static files, etc.)
│   ├── urls.py               # Root URL configuration
│   ├── wsgi.py               # WSGI deployment entry point
│   └── asgi.py               # ASGI deployment entry point
└── notes/                    # The "notes" app
    ├── __init__.py           # Marks the app as a Python package
    ├── apps.py               # App configuration (NotesConfig)
    ├── models.py             # Note model (title, content)
    ├── forms.py              # NoteForm (ModelForm)
    ├── views.py              # CRUD views
    ├── urls.py               # App URL routes
    ├── admin.py              # Admin registration
    ├── tests.py              # Unit tests
    ├── migrations/           # Database schema migrations
    ├── static/notes/         # CSS (styles.css)
    └── templates/            # HTML templates (base + note pages)
```

## Module reference

The table below describes the purpose of every module in the project so a new
developer can understand what each file is responsible for, along with its key
inputs and outputs.

| File | Purpose | Key inputs | Key outputs |
|------|---------|-----------|-------------|
| `manage.py` | Django's command-line entry point. Runs management commands such as `runserver`, `migrate`, `test`, and `createsuperuser`. | Command-line arguments | Executes the requested management command |
| `sticky_notes/settings.py` | Central project configuration: installed apps, middleware, database (SQLite), templates, static files, password validators, and the secret key. | Read at startup by Django | Settings values used across the project |
| `sticky_notes/urls.py` | Root URL configuration. Routes `/admin/` to the Django admin and includes the `notes` app URLs at the site root. | Incoming request paths | Dispatches to the matching view |
| `sticky_notes/wsgi.py` / `asgi.py` | Server entry points for production deployment (WSGI for traditional servers, ASGI for async servers). | Server process | A callable application object |
| `notes/models.py` | Defines the `Note` model with `title` (`CharField`, max 255) and `content` (`TextField`). `__str__` returns the title. | — | `Note` ORM model and database table |
| `notes/forms.py` | Defines `NoteForm`, a `ModelForm` bound to `Note`, exposing the `title` and `content` fields for create/edit. | Submitted POST data | A validated form / model instance |
| `notes/views.py` | The CRUD view functions: `note_list`, `note_detail`, `note_create`, `note_update`, `note_delete`. Each takes the HTTP request (and a `pk` where relevant) and returns a rendered page or a redirect. | `request`, `pk` | Rendered template or HTTP redirect |
| `notes/urls.py` | Maps the app's URL patterns to the view functions and gives each route a name (`note_list`, `note_detail`, etc.). | Request paths | The view to run for each path |
| `notes/admin.py` | Hook for registering models with the Django admin. The `Note` model is not currently registered here. | — | Admin site registrations |
| `notes/apps.py` | App configuration class (`NotesConfig`) that Django uses to load the `notes` app. | — | App config metadata |
| `notes/tests.py` | Unit tests covering the `Note` model and the list, detail, update, and delete views. | Test runner | Pass/fail results |
| `notes/migrations/` | Auto-generated database schema migrations that build and evolve the `notes` tables. | `migrate` command | Database schema changes |
| `notes/templates/` | HTML templates: `base.html` (shared layout) and the `notes/` page templates for the list, detail, and form views. | Context from views | Rendered HTML |
| `notes/static/notes/styles.css` | Custom stylesheet for the application's look and feel. | — | Page styling |

The `notes` app defines a single `Note` model with two fields:

| Field     | Type        | Description                          |
|-----------|-------------|--------------------------------------|
| `title`   | `CharField` | The note title (max 255 characters). |
| `content` | `TextField` | The body text of the note.           |

## URL routes

| URL                      | Name          | Description                  |
|--------------------------|---------------|------------------------------|
| `/`                      | `note_list`   | List all notes.              |
| `/note/<pk>/`            | `note_detail` | View a single note.          |
| `/note/new/`             | `note_create` | Create a new note.           |
| `/note/<pk>/edit/`       | `note_update` | Edit an existing note.       |
| `/note/<pk>/delete/`     | `note_delete` | Delete a note.               |
| `/admin/`                | —             | Django admin interface.      |

## Running the tests

The `notes` app includes unit tests covering the `Note` model and the list,
detail, update, and delete views. From the `sticky_notes` directory, run:

```bash
python manage.py test
```

## Diagrams

Design diagrams for the application are included in the repository root:

- `sticky_note_case_diagram.png` – use case diagram
- `sticky_note_class_diagram.png` – class diagram
- `sticky_notes_sequence.png` – sequence diagram
