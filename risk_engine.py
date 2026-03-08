def calculate_risk_score(symptoms: list[str], medicines: list[str], side_effects: list[str], age: int, gender: str) -> dict:
    score = 0
    level = "Low"
    recommendation = "Continue monitoring. Seek advice if condition worsens."

    # simplistic rule-based scoring
    score += len(symptoms) * 10
    score += len(side_effects) * 15
    score += len(medicines) * 5

    if age > 65 or age < 12:
        score += 15

    if score > 50:
        level = "Moderate"
        recommendation = "Consider medical consultation soon."
    if score > 80:
        level = "High"
        recommendation = "Seek medical attention immediately."

    score = min(score, 100) # cap at 100%

    return {
        "risk_score": score,
        "risk_level": level,
        "recommendation": recommendation
    }
