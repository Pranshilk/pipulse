from fastapi import FastAPI, HTTPException
from stats import get_stats
from pydantic import BaseModel
class Stats(BaseModel):
    CPU: float
    RAM: float
    Disk: float

app = FastAPI()

@app.get("/")
def home():
    return {"message": "PiPulse is running"}

@app.get("/stats",response_model=Stats)
def stats():
    return get_stats()
@app.get("/stats/{name}")
def one_stat(name: str):
    stats = get_stats()
    if name not in stats:
                raise HTTPException(status_code=404, detail="Unknown stat")
    return {name : stats[name]}