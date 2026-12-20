# PiPulse

A Python system monitor for CPU, memory and disk usage. **In progress.**

## Features
- Live readings with high-usage warnings
- History saved to a CSV file
- Temperature on Raspberry Pi (not yet tested on a Pi)

## API
Start the server:
```
fastapi dev main.py
```

| Endpoint | Returns |
|---|---|
| `GET /` | a status message |
| `GET /stats` | CPU, RAM and disk usage and temperature |
| `GET /stats/{name}` | one reading, or 404 if unknown |

Interactive docs: http://127.0.0.1:8000/docs

## Run it
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 monitor.py
```
Press Control+C to stop.

## Planned
FastAPI, a React dashboard, PostgreSQL and Raspberry Pi deployment.
