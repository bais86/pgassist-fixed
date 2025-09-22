from __future__ import annotations
from celery import shared_task
from api.db import get_pool
from api.retrieval.embeddings import embed_texts
from textwrap import wrap
import json

@shared_task
def ingest_document(tenant_id: str, title: str, path: str, content: str, roles: list[str] | None = None):
    chunks = [' '.join(wrap(content, 800))] if len(content) < 800 else [content[i:i+800] for i in range(0, len(content), 800)]
    embeddings = embed_texts(chunks)
    role_json = roles if roles is not None else ["reader"]
    with get_pool().connection() as conn, conn.cursor() as cur:
        for idx, (chunk, emb) in enumerate(zip(chunks, embeddings)):
            cur.execute("""                INSERT INTO docs (tenant_id, source, path, title, content, chunk_idx, embedding, role_access)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s::jsonb)
            """, (tenant_id, 'manual', path, title, chunk, idx, emb, json.dumps(role_json)))
        conn.commit()
    return {"chunks": len(chunks)}
