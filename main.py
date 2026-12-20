from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from stats import get_stats, get_temperature

class Stats(BaseModel):
    CPU: float
    RAM: float
    Disk: float
    Temperature: Optional[float] = None

app = FastAPI()

@app.get("/")
def home():
    return {"message": "PiPulse is running"}

@app.get("/stats", response_model=Stats)
def stats():
    readings = get_stats()
    readings["Temperature"] = get_temperature()
    return readings

@app.get("/stats/{name}")
def one_stat(name: str):
    readings = get_stats()
    readings["Temperature"] = get_temperature()
    if name not in readings:
        raise HTTPException(status_code=404, detail="Unknown stat")
    return {name: readings[name]}