from pptx import Presentation

def read_pptx(file_path: str) -> str:
    """Extract text from a PowerPoint file"""
    prs = Presentation(file_path)
    text = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text.append(shape.text)
    return "\n".join(text)