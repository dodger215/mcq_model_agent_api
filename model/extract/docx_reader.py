from docx import Document

def read_docx(file_path: str) -> str:
    """Extract text from a Word document"""
    doc = Document(file_path)
    return "\n".join([paragraph.text for paragraph in doc.paragraphs])