# Initialize extract package
from .pdf_reader import read_pdf
from .pptx_reader import read_pptx 
from .docx_reader import read_docx

__all__ = ['read_pdf', 'read_pptx', 'read_docx']  # Updated to read_pptx