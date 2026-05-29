# Travel Visualization Pro

A Django data-visualization demo for exploring travel records. The project
imports a small travel CSV, stores records in SQLite during local development,
and renders an interactive dashboard with geographic and demographic views.

## Features

- CSV import endpoint for travel records
- Dashboard view for trip duration, destination, nationality, and cost patterns
- Model training script for simple trip-related prediction experiments
- Static visual assets for the dashboard

## Tech Stack

- Python
- Django
- Pandas
- Joblib
- HTML and CSS

## Project Structure

```text
manage.py
travel_viz/                 # Django project settings
analysis/                   # Data model, views, URLs
templates/dashboard.html    # Dashboard page
static/img/                 # Dashboard images
train_model.py              # Local model training script
Travel details dataset.csv  # Small demo dataset
trip_model.pkl              # Small demo model artifact
```

## Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## Environment

Optional environment variables:

```text
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

## Compliance Notes

This repository contains a small demo dataset and local project code only. Local
database files, virtual environments, generated caches, and personal course
documents are excluded.
