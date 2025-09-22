CREATE TABLE IF NOT EXISTS tenants (id TEXT PRIMARY KEY, name TEXT NOT NULL DEFAULT 'default');

CREATE TABLE IF NOT EXISTS docs (
  id BIGSERIAL PRIMARY KEY,
  tenant_id TEXT NOT NULL DEFAULT 'demo',
  source TEXT NOT NULL DEFAULT 'manual',
  path TEXT NOT NULL,
  title TEXT NOT NULL,
  content TEXT NOT NULL,
  chunk_idx INT NOT NULL DEFAULT 0,
  ts tsvector GENERATED ALWAYS AS (to_tsvector('english', content)) STORED,
  embedding vector(384),
  role_access jsonb NOT NULL DEFAULT '["reader"]'
);

CREATE TABLE IF NOT EXISTS queries (
  id BIGSERIAL PRIMARY KEY,
  tenant_id TEXT NOT NULL,
  question TEXT NOT NULL,
  user_role TEXT NOT NULL DEFAULT 'reader',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS answers (
  id BIGSERIAL PRIMARY KEY,
  query_id BIGINT NOT NULL REFERENCES queries(id) ON DELETE CASCADE,
  answer_text TEXT NOT NULL,
  citations TEXT[] NOT NULL,
  confidence REAL NOT NULL DEFAULT 0,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
