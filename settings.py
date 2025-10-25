from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+psycopg://turbo:turbo@db:5432/turbo"
    QDRANT_URL: str = "http://qdrant:6333"
    EMBED_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    OLLAMA_URL: str = "http://ollama:11434"
    OLLAMA_MODEL: str = "llama3.1"
    MINIO_ENDPOINT: str = "minio:9000"
    MINIO_ACCESS_KEY: str = "minio"
    MINIO_SECRET_KEY: str = "minio123"
    MINIO_BUCKET: str = "uploads"
    JWT_SECRET: str = "dev-secret-change"
    REDIS_URL: str = "redis://redis:6379/0"

settings = Settings()
