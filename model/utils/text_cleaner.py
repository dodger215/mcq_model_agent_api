import re

def clean_text(text: str) -> str:
    """Clean and preprocess text for MCQ generation"""
    # Remove excessive whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Remove special characters except those needed for context
    text = re.sub(r'[^\w\s.,;:?!-]', '', text)
    
    # Remove page numbers and headers/footers if detected
    text = re.sub(r'\bpage\s*\d+\b', '', text, flags=re.IGNORECASE)
    
    return text