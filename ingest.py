import io
from pypdf import PdfReader
from .storage import get_object_bytes
from .llm import ollama_embed
from qdrant_client import QdrantClient
from qdrant_client.http import models
from .settings import settings

qdr = QdrantClient(url=settings.QDRANT_URL)
COL = "turbo_chunks"

def ensure_collection():
    try:
        qdr.get_collection(COL)
    except Exception:
        qdr.recreate_collection(
            collection_name=COL,
            vectors_config=models.VectorParams(size=768, distance=models.Distance.COSINE),
        )
ensure_collection()

async def ingest_file(project_id: int, key: str):
    raw = get_object_bytes(key)
    text = None
    if key.lower().endswith((".pdf",)):
        reader = PdfReader(io.BytesIO(raw))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    else:
        try:
            text = raw.decode("utf-8")
        except Exception:
            text = ""
    chunks = _chunk(text)
    embeds = await ollama_embed([c["text"] for c in chunks])
    qdr.upsert(collection_name=COL, points=[
        models.PointStruct(id=int(f"{project_id}{i:05d}"), vector=embeds[i], payload={"project_id": project_id, **chunks[i]})
        for i in range(len(chunks))
    ])
    return {"chunks": len(chunks)}

def _chunk(text: str, max_chars: int = 1200, overlap: int = 150):
    out = []
    i = 0
    while i < len(text):
        out.append({"text": text[i:i+max_chars]})
        i += max_chars - overlap
    return out
