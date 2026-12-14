from fastapi import FastAPI
from stats import get_stats

app = FastAPI()

@app.get("/")
def home():
    return {"message": "PiPulse is running"}

@app.get("/stats")
def stats():
    return get_stats()