import ollama
import json

def generate_completion(prompt: str) -> str:
    try:
        response = ollama.chat(model='llama3', messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error connecting to Ollama: {e}"

def summarize_interaction(medicine_a: str, medicine_b: str) -> str:
    prompt = f"Briefly explain the potential interaction between {medicine_a} and {medicine_b} in 2-3 sentences. Focus on educational safety."
    return generate_completion(prompt)

def parse_prescription(text: str) -> str:
    prompt = f"""
    Extract the list of medicines from the following prescription OCR text.
    Return ONLY a highly structured JSON array of objects with keys "name" and "salt".
    Ensure the output is valid JSON without any markdown formatting block.
    
    Text:
    {text}
    """
    response = generate_completion(prompt)
    try:
        # Try to clean up markdown if Model returns it
        response_clean = response.strip()
        if response_clean.startswith("```json"):
            response_clean = response_clean[len("```json"):].strip()
        if response_clean.endswith("```"):
            response_clean = response_clean[:-3].strip()
        
        # Verify it parses properly, otherwise return raw string
        json.loads(response_clean)
        return response_clean
    except Exception:
        return response

def explain_symptoms(symptom_text: str) -> str:
    prompt = f"Provide a brief, supportive, and educational overview of the following symptoms: {symptom_text}. Include a strong disclaimer that this is not medical advice and you are just an AI. Do not diagnose."
    return generate_completion(prompt)
