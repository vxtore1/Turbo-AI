# TurboAI-Free
Open-source “Turbo AI but free” — upload audio/video/PDF/text → transcribe → generate notes, flashcards, quizzes → RAG chat.

## Stack
- **Frontend:** Next.js + Tailwind
- **API:** FastAPI
- **LLM:** Ollama (Llama 3.x) by default
- **Embeddings:** nomic-embed-text via Ollama (or Sentence-Transformers)
- **Vector DB:** Qdrant
- **DB:** PostgreSQL
- **Storage:** MinIO (S3 compatible)
- **Workers:** Celery + Redis

## Quick Start (Local, Docker Compose)
```bash
cp .env.example .env
docker compose up -d --build
# In a separate terminal, pull models inside the ollama container:
docker exec -it $(docker ps -qf name=ollama) ollama pull llama3.1
docker exec -it $(docker ps -qf name=ollama) ollama pull nomic-embed-text
# Frontend at http://localhost:3000 (when run locally) or use Next dev script.
```

## One-Click Deploy
- **Railway:** Use the `railway.json` template. Click “Deploy on Railway” and point to this repo.
- **Render:** Use `render.yaml` Blueprint.
- **Docker:** Compose file works anywhere Docker is available.

> Note: Free-tier resources vary by platform. You might need to tweak instance sizes or disable the GPU bits.

## Monorepo
```
backend/ (FastAPI, Celery)
frontend/ (Next.js UI)
scripts/ (db init scripts)
docker-compose.yml
render.yaml
railway.json
```

## License
MIT
