from fastapi import UploadFile, HTTPException
import os
from model.extract import read_pptx, read_pdf, read_docx
from model.utils.text_cleaner import clean_text
from io import BytesIO
import tempfile

async def process_file(file: UploadFile):
    file_ext = os.path.splitext(file.filename)[1].lower()
    

    with tempfile.NamedTemporaryFile(delete=False, suffix=file_ext) as temp_file:
        content = await file.read()
        temp_file.write(content)
        temp_path = temp_file.name
    
    try:
        if file_ext == '.pdf':
            text = read_pdf(temp_path)
        elif file_ext == '.pptx':
            text = read_pptx(temp_path)
        elif file_ext == '.docx':
            text = read_docx(temp_path)
        else:
            raise HTTPException(status_code=400, detail="Unsupported file format")
        
        return clean_text(text)
    finally:
        # Clean up temp file
        os.unlink(temp_path)