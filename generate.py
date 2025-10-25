from .llm import ollama_complete

NOTES_SYS = "Organize the user's transcript into clean, hierarchical lecture notes with concise bullets, equations in LaTeX when needed, and short examples."
CARDS_SYS = "Create high-quality flashcards in 'Q: ...\nA: ...' format. Prefer atomic facts."
QUIZ_SYS = "Create a short assessment with 8 MCQs, 4 true/false, and 3 short answers. Provide an answer key at the end."

async def generate_notes(project_id: int, text_key: str):
    prompt = "Here is the content to summarize into notes:\n\n" + text_key
    out = await ollama_complete(prompt, system=NOTES_SYS)
    return {"notes": out}

async def generate_flashcards(project_id: int, text_key: str):
    prompt = "Create flashcards from the following content:\n\n" + text_key
    out = await ollama_complete(prompt, system=CARDS_SYS)
    return {"flashcards": out}

async def generate_quiz(project_id: int, text_key: str):
    prompt = "Create a quiz from the following content:\n\n" + text_key
    out = await ollama_complete(prompt, system=QUIZ_SYS)
    return {"quiz": out}
