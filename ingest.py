import os, re, html, json, urllib.request
from api.db import get_pool
from api.retrieval.embeddings import embed_texts

URL = os.environ["URL"]

def fetch(url: str):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        raw = r.read().decode("utf-8","ignore")
    # title
    m = re.search(r"<title>(.*?)</title>", raw, flags=re.S|re.I)
    title = m.group(1).strip() if m else url
    # strip scripts/styles then tags
    clean = re.sub(r"<(script|style)[^>]*>.*?</\\1>", " ", raw, flags=re.S|re.I)
    clean = re.sub(r"<[^>]+>", " ", clean)
    clean = html.unescape(clean)
    clean = re.sub(r"\\s+", " ", clean).strip()
    return title, clean

title, text = fetch(URL)
# simple chunking
chunks = [text[i:i+1200] for i in range(0, len(text), 1200)]
embs = embed_texts(chunks)

# write to DB (NOTE: use the pool context)
with get_pool().connection() as conn, conn.cursor() as cur:
    for idx, (chunk, emb) in enumerate(zip(chunks, embs)):
        cur.execute("""
            INSERT INTO docs (tenant_id, source, path, title, content, chunk_idx, embedding, role_access)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s::jsonb)
        """, ("demo","web",URL,title,chunk,idx,emb,json.dumps(["reader"])))
    conn.commit()

print({"url": URL, "title": title, "chunks": len(chunks)})
