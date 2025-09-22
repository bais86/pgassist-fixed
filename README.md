# PG‑Assist Fixed Starter

Minimal FastAPI + Postgres (pgvector) + Celery that actually runs on Docker.

## Run

```powershell
cd pgassist-fixed
# NOTE: docker commands may require sudo
copy .env.example .env
docker compose up -d --build
# optional: make ingest-readme
curl http://localhost:8001/health
curl http://localhost:8001/query -Method POST -Headers @{ "Content-Type" = "application/json" } -Body '{"tenant_id":"demo","question":"How do I authenticate?","user_role":"reader"}'
```

Adminer: http://localhost:8081  (Server: postgres, DB: pgassist, user/pass: postgres/postgres)
