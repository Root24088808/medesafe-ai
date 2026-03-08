def analyze_symptoms(symptoms_text: str) -> dict:
    symptoms_text = symptoms_text.lower()
    guidance = []
    level = "Low"

    if "fever" in symptoms_text and "headache" in symptoms_text:
        guidance.append("Consider resting and staying hydrated.")
        level = "Moderate"

    if "chest pain" in symptoms_text or "shortness of breath" in symptoms_text:
        guidance.append("Immediate medical attention is recommended for severe symptoms like chest pain or extreme shortness of breath.")
        level = "High"

    if not guidance:
        guidance.append("Monitor your symptoms. If they persist or worsen, please consult a healthcare professional.")

    return {
        "guidance": guidance,
        "warning_level": level
    }
