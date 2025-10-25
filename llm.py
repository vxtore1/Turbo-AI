import httpx
from .settings import settings

async def ollama_complete(prompt: str, system: str = "You are a helpful study assistant.") -> str:
    payload = {"model": settings.OLLAMA_MODEL, "prompt": f"<|system|>{system}\n<|user|>{prompt}\n<|assistant|>", "stream": False}
    async with httpx.AsyncClient(timeout=120) as client:
        r = await client.post(f"{settings.OLLAMA_URL}/api/generate", json=payload)
        r.raise_for_status()
        data = r.json()
        return data.get("response", "")

async def ollama_embed(texts: list[str]) -> list[list[float]]:
    payload = {"model": "nomic-embed-text", "input": texts}
    async with httpx.AsyncClient(timeout=120) as client:
        r = await client.post(f"{settings.OLLAMA_URL}/api/embeddings", json=payload)
        r.raise_for_status()
        return r.json()["data"]["embeddings"]
