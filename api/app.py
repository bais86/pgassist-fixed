from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .config import settings
from .db import get_pool
from .retrieval.search import retrieve_with_rerank
from .retrieval.generate import generate_answer

app = FastAPI(title="PG-Assist Fixed", version="0.0.1")
app.add_middleware(CORSMiddleware, allow_origins=settings.ALLOWED_ORIGINS.split(',') if settings.ALLOWED_ORIGINS else ['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])

class QueryPayload(BaseModel):
    tenant_id: str
    question: str
    user_role: str = "reader"

@app.get("/health")
def health():
    try:
        with get_pool().connection() as conn, conn.cursor() as cur:
            cur.execute("SELECT 1")
            cur.fetchone()
    except Exception as e:
        return {"ok": False, "db": False, "error": str(e)}
    return {"ok": True}

@app.post("/query")
def query(payload: QueryPayload):
    try:
        cands = retrieve_with_rerank(payload.question, payload.tenant_id, payload.user_role, limit=10)
        context = "\n\n".join([c["content"] for c in cands[:3]])
        ans = generate_answer(payload.question, context)
        with get_pool().connection() as conn, conn.cursor() as cur:
            cur.execute("INSERT INTO queries (tenant_id, question, user_role) VALUES (%s,%s,%s) RETURNING id", (payload.tenant_id, payload.question, payload.user_role))
            qid = cur.fetchone()[0]
            cur.execute("INSERT INTO answers (query_id, answer_text, citations, confidence) VALUES (%s,%s,%s,%s)", (qid, ans["text"], [c['path'] for c in cands], ans.get("confidence",0.0)))
            conn.commit()
        return ans
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
