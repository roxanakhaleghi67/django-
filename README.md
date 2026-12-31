# django- · TaskBoard

[![CI](https://github.com/roxanakhaleghi67/django-/actions/workflows/ci.yml/badge.svg)](https://github.com/roxanakhaleghi67/django-/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](requirements.txt)

> A small, complete **Django 5** project: a Persian (RTL) kanban TaskBoard with server-rendered templates, a JSON API and a test suite. A clean starting point for a real Django app.
>
> یک پروژهٔ کامل و کوچک **جنگو ۵**: تختهٔ کار کانبانِ فارسی و راست‌به‌چپ با قالب‌های سمت‌سرور، یک API جیسون و تست. نقطهٔ شروعی تمیز برای یک اپ جنگو.

**Static UI preview:** https://roxanakhaleghi67.github.io/django-/
*(GitHub Pages only serves static files, so the preview is a client-side mirror of the real server UI; the Django app itself runs with the commands below.)*

## Features | امکانات

- Models with `TextChoices` status and priority, `advance()` workflow.
- Three columns rendered from the database (todo / doing / done).
- Add, advance and delete tasks with POST forms and CSRF protection.
- JSON API at `/api/tasks/` and the Django admin at `/admin/`.
- RTL Persian template, no front-end framework, no CDN.

## Quickstart | شروع سریع

```bash
git clone https://github.com/roxanakhaleghi67/django-
cd django-
python -m venv .venv && . .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser                  # optional, for /admin/
python manage.py runserver
# open http://127.0.0.1:8000/
```

## Endpoints | مسیرها

| Path | Method | Purpose |
|---|---|---|
| `/` | GET | Board with three columns |
| `/tasks/new/` | POST | Create a task |
| `/tasks/<id>/advance/` | POST | Move a task to the next status |
| `/tasks/<id>/delete/` | POST | Delete a task |
| `/api/tasks/` | GET | JSON list of tasks |
| `/admin/` | GET | Django admin |

## Tests | تست‌ها

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test        # 8 tests
```

CI runs the same three commands on Python 3.10 and 3.12.

## Project layout | ساختار

```
manage.py
taskboard/            # project: settings, urls, wsgi, asgi
board/                # app: models, views, urls, admin, tests
  migrations/         # 0001_initial
  templates/board/    # index.html (server-rendered, RTL)
docs/index.html       # static client-side preview for GitHub Pages
requirements.txt
```

## Configuration | پیکربندی

| Env var | Default | Meaning |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev key | **Set a real value in production** |
| `DJANGO_DEBUG` | `1` | set `0` in production |
| `DJANGO_ALLOWED_HOSTS` | `*` | comma-separated hosts |

No secret is stored in the repository.

## License

MIT © 2026 Roksana Khaleghi
