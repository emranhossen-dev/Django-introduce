# Emran Hossen Portfolio (Frontend Phase)

This repository contains the frontend-first Django scaffold for Emran Hossen's portfolio platform.

## Included in this phase

- Modular Django project structure (`config`, `apps/core`)
- Responsive frontend templates (home, about, projects, project detail, blog, blog detail, services, contact, auth pages)
- Shared UI partials (`navbar`, `footer`) and static assets (`main.css`, `main.js`)
- Basic SEO meta tags and structured data block on home page
- Auth-ready routes (`login`, `logout`, protected dashboard view)
- Production-ready baseline files (`Dockerfile`, `docker-compose.yml`, `.env.example`)

## Quick start

```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Docker run

1. Copy `.env.example` to `.env`.
2. Run:

```bash
docker compose up --build
```

## Next phase (backend implementation)

- Dynamic models: projects, blog posts, services, contact submissions
- Admin customization and role-based access
- REST API + JWT auth
- PostgreSQL/Redis integration in Django settings
- Caching, task queue, and production observability
