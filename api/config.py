import os
from pydantic import BaseModel
class Settings(BaseModel):
    APP_ENV: str = os.getenv("APP_ENV","dev")
    SECRET_KEY: str = os.getenv("SECRET_KEY","change-me")
    PORT: int = int(os.getenv("PORT","8000"))
    ALLOWED_ORIGINS: str = os.getenv("ALLOWED_ORIGINS","*")
    DATABASE_URL: str = os.getenv("DATABASE_URL","postgresql://postgres:postgres@postgres:5432/pgassist")
    REDIS_URL: str = os.getenv("REDIS_URL","redis://redis:6379/0")
    REQUIRE_JWT: bool = os.getenv("REQUIRE_JWT","false").lower()=="true"
    EMBEDDINGS_PROVIDER: str = os.getenv("EMBEDDINGS_PROVIDER","stub")
    EMBED_DIM: int = int(os.getenv("EMBED_DIM","384"))
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER","stub")
settings = Settings()
