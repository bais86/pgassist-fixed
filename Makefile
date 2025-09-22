.PHONY: up down build restart db-init ingest-readme query

up:
	docker compose up -d --build

down:
	docker compose down

build:
	docker compose build

restart:
	docker compose down && docker compose up -d --build

db-init:
	docker compose exec postgres bash -lc 'psql -U $$POSTGRES_USER -d $$POSTGRES_DB -f /docker-entrypoint-initdb.d/01-extensions.sql && 	  psql -U $$POSTGRES_USER -d $$POSTGRES_DB -f /docker-entrypoint-initdb.d/02-schema.sql && 	  psql -U $$POSTGRES_USER -d $$POSTGRES_DB -f /docker-entrypoint-initdb.d/03-rls.sql && 	  psql -U $$POSTGRES_USER -d $$POSTGRES_DB -f /docker-entrypoint-initdb.d/04-sample-data.sql'

ingest-readme:
	docker compose exec worker bash -lc "python - << 'PY'\nfrom pathlib import Path\nfrom worker.tasks.ingest import ingest_document\ntext = Path('README.md').read_text() if Path('README.md').exists() else 'PG-Assist README placeholder.'\nprint(ingest_document('demo','README','README.md',text,['reader']))\nPY"

query:
	curl http://localhost:8000/query -Method POST -Headers @{ "Content-Type" = "application/json" } -Body '{"tenant_id":"demo","question":"How do I authenticate?","user_role":"reader"}'
