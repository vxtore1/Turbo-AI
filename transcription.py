from faster_whisper import WhisperModel
from .storage import get_object_bytes
from .workers import task

model = WhisperModel("medium", device="cpu", compute_type="int8")

@task
def transcribe_job(project_id: int, key: str):
    audio = get_object_bytes(key)
    segments, info = model.transcribe(audio, beam_size=5)
    text = "\n".join([seg.text for seg in segments])
    return {"project_id": project_id, "key": key, "text": text}
