# Knowledge Base / Support Docs API — Week 2 (Django Core & ORM)

## Overview
Django + PostgreSQL backend for the Knowledge Base / Support Docs API, implementing normalized models (`Category`, `Tag`, `Document`), Django Admin customization, bulk database seeding, ORM practice queries, N+1 query optimization, and Django Debug Toolbar profiling.

## Tech Stack
- **Language / Framework:** Python 3.12, Django
- **Database:** PostgreSQL 17 (`psycopg2-binary`)
- **Configuration:** `python-dotenv`
- **Profiling:** `django-debug-toolbar`

## Project Structure
```text
kb_api/
├── manage.py
├── orm_practice.py
├── requirements.txt
├── .env.example
├── .gitignore
├── kb_api/
│   ├── settings.py
│   └── urls.py
├── documents/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   └── management/commands/seed_data.py
├── templates/documents/
│   └── document_list.html
└── screenshots/
    ├── unoptimized_debug_toolbar.png
    └── optimized_debug_toolbar.png