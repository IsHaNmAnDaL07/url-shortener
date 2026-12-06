from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "URL Shortener API is running"}