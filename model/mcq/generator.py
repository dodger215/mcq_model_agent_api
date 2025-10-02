import google.generativeai as genai
from typing import List, Dict, Optional
import time
import json
from google.api_core import exceptions


def generate_mcq_from_text(
    text: str,
    api_key: str,
    num_questions: int,
    models: Optional[List[str]] = None
) -> List[Dict]:
    """
    Generate multiple-choice questions (MCQs) from text using Google's Gemini models.

    Args:
        text (str): Input text to generate questions from.
        api_key (str): Google Generative AI API key.
        num_questions (int): Number of MCQs to generate.
        models (List[str], optional): List of model names to try in order.

    Returns:
        List[Dict]: A list of MCQ dicts with keys:
            - title
            - question
            - options (dict with 'A'...'D')
            - answer
            - explanation
    """
    genai.configure(api_key=api_key)

    # Default fallback models if none provided
    if not models:
        models = [
            "models/gemini-2.5-flash",
            "models/gemini-pro-latest",
        ]

    # Prompt template
    prompt = f"""
Generate exactly {num_questions} multiple-choice questions (MCQs) from the following text:

\"\"\"{text}\"\"\"

Format the output as a JSON array. Each item in the array should be a JSON object with the following fields:
- title: A short descriptive title for the question (or the text theme)
- question: The question text
- options: A dictionary with keys 'A', 'B', 'C', and 'D' representing the choices
- answer: The correct option key ('A', 'B', 'C', or 'D')
- explanation: A brief explanation of why the answer is correct

Example format:
[
  {{
    "question": "What is the capital of France?",
    "options": {{
      "A": "Berlin",
      "B": "London",
      "C": "Paris",
      "D": "Madrid"
    }},
    "answer": "C",
    "explanation": "Paris is the capital of France."
  }}
]

Only return the JSON. Do not include any other text or markdown.
"""

    # Try each model until one succeeds
    for model_name in models:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(prompt)

            # Clean markdown wrappers if present
            json_str = (
                response.text.strip()
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            mcqs = json.loads(json_str)

            # Validate structure
            if isinstance(mcqs, list) and all("question" in q and "options" in q for q in mcqs):
                return mcqs
            else:
                print(f"⚠️ Model {model_name} returned unexpected format, trying next model...")

        except exceptions.ResourceExhausted:
            print(f"⏳ Rate limit exceeded for {model_name}. Waiting 60 seconds...")
            time.sleep(60)
            continue
        except Exception as e:
            print(f"❌ Error with {model_name}: {e}")
            continue

    raise Exception("All models failed or rate limits exceeded. Please try again later.")
