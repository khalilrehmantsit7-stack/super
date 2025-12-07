from fastapi import APIRouter, UploadFile, File, Form, HTTPException, BackgroundTasks
from typing import Optional
from app import schemas, models
from app.services.speech import SpeechService
from app.services.translate import TranslationService
from app.services.pdf import PDFService
from datetime import datetime

router = APIRouter()

speech_service = SpeechService()
translation_service = TranslationService()
pdf_service = PDFService()

# Mock DB
firs_db = {}

async def process_fir_background(fir_id: int, text: str, language: str, audio_file: bytes = None):
    """
    Background task to process FIR: STT -> Translate -> PDF -> Notify
    """
    print(f"Processing FIR {fir_id}...")
    
    # 1. STT
    if audio_file:
        text = await speech_service.transcribe(audio_file)
        firs_db[fir_id]['text_original'] = text
    
    # 2. Translate
    translated = await translation_service.translate(text, target_lang="en") # Assuming police wants EN
    firs_db[fir_id]['text_police_format'] = translated
    
    # 3. PDF
    pdf_path = pdf_service.generate_fir_pdf({
        "id": fir_id,
        "status": "completed",
        "content_text": translated,
        "language": language
    })
    firs_db[fir_id]['pdf_path'] = pdf_path
    firs_db[fir_id]['status'] = "completed"
    
    # 4. WhatsApp Notification (Mock)
    print(f"Sending WhatsApp notification for FIR {fir_id} with PDF {pdf_path}")

@router.post("/fir/create", response_model=schemas.FIRResponse)
async def create_fir(
    background_tasks: BackgroundTasks,
    text: Optional[str] = Form(None),
    language: str = Form("en"),
    lat: Optional[float] = Form(None),
    lng: Optional[float] = Form(None),
    audio: Optional[UploadFile] = File(None)
):
    fir_id = len(firs_db) + 1
    
    new_fir = {
        "id": fir_id,
        "text_original": text,
        "language_from": language,
        "location_lat": lat,
        "location_lng": lng,
        "status": "processing",
        "created_at": datetime.utcnow(),
        "pdf_path": None,
        "text_police_format": None
    }
    firs_db[fir_id] = new_fir
    
    audio_content = None
    if audio:
        audio_content = await audio.read()
        
    background_tasks.add_task(process_fir_background, fir_id, text, language, audio_content)
    
    return new_fir

@router.get("/fir/status/{id}", response_model=schemas.FIRResponse)
def get_fir_status(id: int):
    if id not in firs_db:
        raise HTTPException(status_code=404, detail="FIR not found")
    
    fir = firs_db[id]
    # Map internal dict to schema
    return {
        "id": fir["id"],
        "status": fir["status"],
        "pdf_url": f"/download/{id}" if fir["pdf_path"] else None,
        "created_at": fir["created_at"],
        "text_original": fir["text_original"],
        "language_from": fir["language_from"],
        "text_police_format": fir["text_police_format"]
    }

@router.get("/health", response_model=schemas.HealthCheck)
def health_check():
    return {"status": "ok"}
