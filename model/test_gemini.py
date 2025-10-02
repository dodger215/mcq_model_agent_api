import google.generativeai as genai

def test_generative_ai(key: str):
    """Test Google Generative AI with current model names"""
    genai.configure(api_key=key)
    
    print("=== Testing Google Generative AI ===")
    
    # Use one of these working models
    working_models = [
        'models/gemini-1.5-pro-latest',
        'models/gemini-1.5-flash-latest'
    ]
    
    for model_name in working_models:
        print(f"\n--- Testing model: {model_name} ---")
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(
                "Generate exactly 1 MCQ about Python programming. "
                "Format: Question: [question] Options: A) [A] B) [B] C) [C] D) [D] "
                "Answer: [letter] Explanation: [text]"
            )
            
            print("SUCCESS! Response:")
            print(response.text)
            return True
            
        except Exception as e:
            print(f"Failed with {model_name}: {str(e)}")
    
    print("\nAll model tests failed. Check:")
    print("- API key validity")
    print("- Billing is enabled")
    print("- 'Generative Language API' is enabled")
    return False

if __name__ == "__main__":
    # Replace with your actual API key
    API_KEY = "AIzaSyAGzNT_15c9_U4SYcr67P_g9j4XmU9QxUs"  
    test_generative_ai(API_KEY)