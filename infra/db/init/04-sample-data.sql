INSERT INTO tenants (id, name) VALUES ('demo','Demo') ON CONFLICT (id) DO NOTHING;
INSERT INTO docs (tenant_id, source, path, title, content, chunk_idx, role_access)
VALUES ('demo','seed','/getting-started','Getting Started','Authenticate by setting AUTH_TOKEN and calling /login. Rate limit is 100 rpm by default.',0,'["reader"]'::jsonb);
