# FinPortal

A multisite CMS for financial products, built with Django.
This is a portfolio project under active development.

## Run locally

Requirements: [uv](https://docs.astral.sh/uv/) (it installs Python 3.12 itself).

```bash
uv sync
cp .env.example .env        # then set DJANGO_SECRET_KEY
uv run python manage.py migrate
uv run python manage.py runserver
```

Check that it works: <http://127.0.0.1:8000/health/>

## Test and lint

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
```
