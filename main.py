from fastapi import FastAPI
from pydantic import BaseModel
from audio_utils import download_youtube_audio
from transcription import transcribe_audio
from translation import translate_text
from database import save_to_db, fetch_from_db

app = FastAPI(
    title="Transcription & Translation API",
    description="Extracts audio from YouTube, transcribes it, translates it, and saves results.",
    version="1.0.0",
    openapi_url="/openapi.json"
)

class ProcessRequest(BaseModel):
    url: str
    translate_to: str  # 'hi' for Hindi or 'te' for Telugu

@app.post("/process/")
async def process_video(req: ProcessRequest):
    audio_path = download_youtube_audio(req.url)
    transcript, timestamps = transcribe_audio(audio_path)

    transcript_file = f"{audio_path}.txt"
    with open(transcript_file, "w", encoding="utf-8") as f:
        f.write(transcript)

    translated_file = None
    if req.translate_to:
        translated = translate_text(transcript, req.translate_to)
        translated_file = f"{audio_path}_{req.translate_to}.txt"
        with open(translated_file, "w", encoding="utf-8") as f:
            f.write(translated)

    doc_id = save_to_db({
        "url": req.url,
        "audio_file": audio_path,
        "transcript_file": transcript_file,
        "translated_file": translated_file,
        "language": req.translate_to,
        "timestamps": timestamps
    })

    return {"message": "Processing complete", "id": doc_id}

@app.get("/get/{doc_id}")
async def get_file_details(doc_id: str):
    return fetch_from_db(doc_id)
