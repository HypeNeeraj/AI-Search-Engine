# Natural-Language → SQL Engine (FastAPI + JWT)

## Run Backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8080

## Endpoints
POST /auth/login
POST /api/sql/run  (JWT protected)
