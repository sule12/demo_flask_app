
# MyApp: a simple Flask app (no database)

## Run locally
```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py                 # http://127.0.0.1:5000
```

## Run with Gunicorn (as in production)
```bash
gunicorn --bind 0.0.0.0:8000 app:app
```

## Routes
| Route | What it does |
|---|---|
| `/` | Home page |
| `/about` | About page |
| `/contact` | Contact form (messages kept in memory) |
| `/api/health` | JSON health check |

Messages are stored in memory, so they disappear when the app restarts,
and each Gunicorn worker keeps its own list.

## Deploy
Copy `.env.example` to `.env`, set a real `SECRET_KEY`, then follow the
Gunicorn + systemd + Nginx steps. Static files are served from `/var/www/myapp/static/`.