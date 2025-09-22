from .embeddings import embed_texts
from ..db import get_pool
def retrieve_with_rerank(question: str, tenant_id: str, role: str, limit: int = 10):
    embs = embed_texts([question])[0]
    with get_pool().connection() as conn, conn.cursor() as cur:
        cur.execute(
            """            WITH q AS (
              SELECT %s::vector AS qvec, plainto_tsquery('english', %s) AS qts
            )
            SELECT d.id, d.path, d.title, d.content,
                   CASE WHEN d.embedding IS NULL THEN NULL ELSE 1.0 - (d.embedding <#> q.qvec) END AS vscore,
                   ts_rank(d.ts, q.qts) AS ftscore
            FROM docs d, q
            WHERE d.tenant_id = %s
              AND d.role_access @> to_jsonb(ARRAY[%s])
            ORDER BY GREATEST(COALESCE(CASE WHEN d.embedding IS NULL THEN 0 ELSE 1.0 - (d.embedding <#> q.qvec) END, 0),
                              COALESCE(ts_rank(d.ts, q.qts), 0)) DESC
            LIMIT %s
            """,
            (embs, question, tenant_id, role, limit)
        )
        rows = cur.fetchall()
    cands = []
    for r in rows:
        vscore = r[4] if r[4] is not None else 0.0
        ftscore = r[5] if r[5] is not None else 0.0
        cands.append({"id": r[0], "path": r[1], "title": r[2], "content": r[3], "vscore": float(vscore), "ftscore": float(ftscore)})
    return cands
