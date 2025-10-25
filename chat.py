from qdrant_client import QdrantClient
from qdrant_client.http import models
from .llm import ollama_complete, ollama_embed
from .settings import settings

qdr = QdrantClient(url=settings.QDRANT_URL)
COL = "turbo_chunks"

async def chat_with_notes(project_id: int, question: str):
    emb = (await ollama_embed([question]))[0]
    hits = qdr.search(collection_name=COL, query_vector=emb, limit=5, query_filter=models.Filter(
        must=[models.FieldCondition(key="project_id", match=models.MatchValue(value=project_id))]
    ))
    context = "\n\n".join(h.payload["text"] for h in hits)
    prompt = f"Answer the question using the context. Cite with [#] markers.\nContext:\n{context}\n\nQuestion: {question}\nAnswer:"
    out = await ollama_complete(prompt)
    citations = [h.payload.get("source", f"chunk-{i}") for i, h in enumerate(hits, 1)]
    return {"answer": out, "citations": citations}
