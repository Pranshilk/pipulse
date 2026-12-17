from fastapi import FastAPI
from stats import get_stats

app = FastAPI()

@app.get("/")
def home():
    return {"message": "PiPulse is running"}

@app.get("/stats")
def stats():
    return get_stats()
@app.get("/stats/{name}")
def one_stat(name: str):
    stats = get_stats()
    if name not in stats:
                raise HTTPException(status_code=404, detail="Unknown stat")
    return {name : stats[name]}