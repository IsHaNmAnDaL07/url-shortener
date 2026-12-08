from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from database import Base, engine, SessionLocal
from models import URL
import random
import string

Base.metadata.create_all(bind=engine)

app = FastAPI()

class URLCreate(BaseModel):
    url: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def generate_code():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))

@app.post("/shorten")
def shorten_url(url_data: URLCreate, db: Session = Depends(get_db)):
    code = generate_code()
    new_url = URL(code=code, original_url=url_data.url)
    db.add(new_url)
    db.commit()
    return {"short_url": f"http://127.0.0.1:8000/{code}", "original": url_data.url}

@app.get("/{code}")
def redirect(code: str, db: Session = Depends(get_db)):
    url = db.query(URL).filter(URL.code == code).first()
    if not url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    url.clicks += 1
    db.commit()
    return RedirectResponse(url=url.original_url, status_code=301)

@app.get("/stats/{code}")
def stats(code: str, db: Session = Depends(get_db)):
    url = db.query(URL).filter(URL.code == code).first()
    if not url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return {"code": code, "original_url": url.original_url, "clicks": url.clicks}