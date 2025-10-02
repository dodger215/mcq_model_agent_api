from mcq.generator import generate_mcq_from_text
from extract.pdf_reader import read_pdf
from extract.pptx_reader import read_pptx
from extract.docx_reader import read_docx
from utils.text_cleaner import clean_text
import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)


API_KEY = os.getenv('API_KEY')



def main():
    print("MCQ Generator Tool")
    print("Supported file types: PDF, PPTX, DOCX")
    
    file_path = input("Enter file path: ").strip()
    
    if not os.path.exists(file_path):
        print("Error: File not found!")
        return
    
    file_ext = os.path.splitext(file_path)[1].lower()
    
    try:
        # Read file
        if file_ext == '.pdf':
            text = read_pdf(file_path)
        elif file_ext == '.pptx':
            text = read_pptx(file_path)
        elif file_ext == '.docx':
            text = read_docx(file_path)
        else:
            print("Unsupported file format!")
            return
        
        # Process text
        cleaned_text = clean_text(text)
        
        # Generate MCQs with error handling
        mcqs = generate_mcq_from_text(cleaned_text, API_KEY)
        
        # Display results
        print("\nGenerated MCQs:")
        for i, mcq in enumerate(mcqs, 1):
            print(mcq)
            
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()