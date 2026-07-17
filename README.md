# Backend Developer Portfolio

A modern, responsive personal portfolio website that showcases backend
engineering skills. It combines **Django** (admin, ORM, database, page views)
with **FastAPI** (high-performance JSON API), styled with **Tailwind CSS**
(via CDN) and progressively enhanced with **HTMX**.

## Features

- **Hero section** — professional greeting, title (Python Django/FastAPI
  Developer), and a clear "Contact Me" call to action.
- **About Me** — short bio, skill badges, and a downloadable resume link.
- **Projects showcase** — responsive grid of project cards with tech tags and
  GitHub / live links.
- **Contact form** — saves messages to the database, sends an email
  notification, and submits without a full page reload via HTMX.
- **Admin panel** — Django admin configured to manage projects, skills, and
  view contact messages.
- **JSON API** — FastAPI endpoints with automatic OpenAPI docs.
- **100% responsive** — mobile, tablet, and desktop layouts.

## Tech Stack

| Layer     | Technology                                  |
|-----------|---------------------------------------------|
| Backend   | Python, Django, FastAPI                     |
| Frontend  | Django templates, Tailwind CSS (CDN), HTMX  |
| Database  | SQLite (local) / PostgreSQL (production)    |
| Server    | Uvicorn (ASGI)                              |

## Project Structure

```
Portfolio/
├── config/            # Django project (settings, urls, asgi, wsgi)
│   └── asgi.py        # Mounts FastAPI under /api, Django elsewhere
├── core/              # Public site: models, views, forms, admin, templates data
│   ├── models.py      # Project, Skill, Message
│   ├── views.py       # Home page + contact form handling
│   └── management/commands/seed.py
├── api/               # FastAPI service
│   ├── main.py        # FastAPI app object (mounted at /api)
│   ├── router.py      # /api/v1 endpoints (Django ORM via sync_to_async)
│   └── schemas.py     # Pydantic schemas
├── templates/         # Base layout + section/partials
├── static/            # Static assets (incl. files/resume.pdf)
├── requirements.txt
├── .env.example
└── manage.py
```

## Getting Started

### 1. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Configure environment (optional)

```powershell
Copy-Item .env.example .env
```

The defaults use SQLite and print contact emails to the console, so no
changes are required to run locally.

### 4. Apply migrations and seed sample data

```powershell
python manage.py migrate
python manage.py seed
python manage.py createsuperuser
```

### 5. Run the app (Django + FastAPI together)

Because FastAPI is mounted in the ASGI application, run it with Uvicorn:

```powershell
uvicorn config.asgi:application --reload
```

Then open:

- Website: http://127.0.0.1:8000/
- Admin:   http://127.0.0.1:8000/admin/
- API docs (Swagger): http://127.0.0.1:8000/api/docs

> Note: `python manage.py runserver` also works but serves only the Django
> side (WSGI), so the `/api` FastAPI routes will not be available. Use Uvicorn
> to run both together.

## API Endpoints

| Method | Path                  | Description                         |
|--------|-----------------------|-------------------------------------|
| GET    | `/api/v1/projects`    | List all projects                   |
| GET    | `/api/v1/skills`      | List all skills                     |
| POST   | `/api/v1/messages`    | Submit a contact message            |
| GET    | `/api/health`         | Health check                        |
| GET    | `/api/docs`           | Swagger UI (OpenAPI)                |

### Example: submit a message

```bash
curl -X POST http://127.0.0.1:8000/api/v1/messages \
  -H "Content-Type: application/json" \
  -d '{"name":"Jane","email":"jane@example.com","subject":"Hi","body":"Great portfolio!"}'
```

## Using PostgreSQL

Set the following in `.env` and ensure the database exists:

```
DB_ENGINE=postgres
DB_NAME=portfolio
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

Then run `python manage.py migrate` again.

## Customization

- **Content**: add/edit projects and skills, and read messages, in the Django
  admin at `/admin/`.
- **Resume**: replace `static/files/resume.pdf` with your own file.
- **Copy & links**: edit `templates/core/index.html` and the partials in
  `templates/core/partials/`.
