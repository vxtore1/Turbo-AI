from fastapi import FastAPI, UploadFile, File, Depends
from fastapi.middleware.cors import CORSMiddleware
from . import settings
from .auth import get_current_user_optional
from .transcription import transcribe_job
from .ingest import ingest_file
from .generate import generate_notes, generate_flashcards, generate_quiz
from .chat import chat_with_notes
from .storage import s3_client, ensure_bucket
from .models import init_db, Project, SessionLocal
from .export import export_flashcards_csv, export_notes_md, export_quiz_json
from .workers import enqueue

app = FastAPI(title="TurboAI-Free API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    init_db()
    ensure_bucket()

@app.post("/projects")
async def create_project(name: str, user=Depends(get_current_user_optional)):
    db = SessionLocal()
    p = Project(name=name, user_id=user)
    db.add(p); db.commit(); db.refresh(p)
    return {"id": p.id, "name": p.name}

@app.post("/upload")
async def upload(project_id: int, file: UploadFile = File(...)):
    key = f"project-{project_id}/{file.filename}"
    s3_client.upload_fileobj(file.file, settings.settings.MINIO_BUCKET, key)
    enqueue(transcribe_job, project_id=project_id, key=key)
    return {"ok": True, "key": key}

@app.post("/ingest")
async def ingest(project_id: int, key: str):
    return await ingest_file(project_id, key)

@app.post("/generate/notes")
async def gen_notes(project_id: int, key: str):
    return await generate_notes(project_id, key)

@app.post("/generate/flashcards")
async def gen_cards(project_id: int, key: str):
    return await generate_flashcards(project_id, key)

@app.post("/generate/quiz")
async def gen_quiz(project_id: int, key: str):
    return await generate_quiz(project_id, key)

@app.post("/chat")
async def chat(project_id: int, question: str):
    return await chat_with_notes(project_id, question)

@app.get("/export/flashcards.csv")
async def export_cards(project_id: int):
    return await export_flashcards_csv(project_id)

@app.get("/export/notes.md")
async def export_notes(project_id: int):
    return await export_notes_md(project_id)

@app.get("/export/quiz.json")
async def export_q(project_id: int):
    return await export_quiz_json(project_id)
