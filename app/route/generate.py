from fastapi import APIRouter, UploadFile, File, HTTPException
from model.mcq.generator import generate_mcq_from_text
from app.service.model import process_file
from fastapi.responses import JSONResponse
import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)


router = APIRouter()

@router.post("/question/")
async def generate_mcqs(
    file: UploadFile = File(...),
    number: int = File(...)
    ):
    try:
        text = await process_file(file)
        mcqs = generate_mcq_from_text(text, os.getenv('API_KEY'), number)
        return JSONResponse({"question": mcqs})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))