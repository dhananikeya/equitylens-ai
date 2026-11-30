# EquityLens V2 API prototype
Free local FastAPI and embedded DuckDB. No hosting service is configured.

From repository root:
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
python intelligence/export_data.py
uvicorn backend.main:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs. The prototype rebuilds an in-memory database per request for isolation; cache or persist it before scaling. It exposes repository snapshots, not live prices. The frontend is not wired to this API yet. No paid services, credentials, or Foundry enrollment are required.
