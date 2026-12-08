# URL Shortener API

A REST API that shortens URLs using FastAPI + SQLite.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | /shorten | Create a short URL |
| GET | /{code} | Redirect to original URL |
| GET | /stats/{code} | Get click count |

## Run it

```bash
pip install -r requirements.txt
uvicorn app:app --reload   