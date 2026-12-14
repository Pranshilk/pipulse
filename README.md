# PiPulse

A Python system monitor for CPU, memory and disk usage. **In progress.**

## Features
- Live readings with high-usage warnings
- History saved to a CSV file
- Temperature on Raspberry Pi (not yet tested on a Pi)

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