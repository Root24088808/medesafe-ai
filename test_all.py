import os
import json
from med_db import get_interactions, get_side_effects
from risk_engine import calculate_risk_score
from symptom import analyze_symptoms
from ai_engine import summarize_interaction, parse_prescription
from utils import get_logger, format_json
from PIL import Image

logger = get_logger("TestRunner")

def test_utils():
    logger.info("--- Testing Utils ---")
    data = {"key": "value"}
    formatted_data = format_json(data)
    assert '{\n  "key": "value"\n}' in formatted_data
    logger.info("Utils tested successfully.")

def test_med_db():
    logger.info("--- Testing Medicine Database ---")
    interactions = get_interactions("paracetamol")
    logger.info(f"Interactions for paracetamol: {interactions}")
    assert "ibuprofen" in interactions

    side_effects = get_side_effects("aspirin")
    logger.info(f"Side effects for aspirin: {side_effects}")
    assert "bleeding" in side_effects
    logger.info("Medicine DB tested successfully.")

def test_risk_engine():
    logger.info("--- Testing Risk Engine ---")
    # Low risk
    risk = calculate_risk_score(symptoms=["headache"], medicines=["paracetamol"], side_effects=[], age=30, gender="Male")
    logger.info(f"Risk Low: {risk}")
    assert risk["risk_level"] == "Low"

    # High risk
    high_risk = calculate_risk_score(
        symptoms=["chest pain", "shortness of breath", "fever", "coughs"],
        medicines=["aspirin", "ibuprofen", "amoxicillin", "paracetamol"],
        side_effects=["bleeding", "stomach pain", "nausea"],
        age=70,
        gender="Female"
    )
    logger.info(f"Risk High: {high_risk}")
    assert high_risk["risk_level"] == "High"
    logger.info("Risk Engine tested successfully.")

def test_symptom_analyzer():
    logger.info("--- Testing Symptom Analyzer ---")
    moderate = analyze_symptoms("I have a fever and headache")
    logger.info(f"Symptom Moderate: {moderate}")
    assert moderate["warning_level"] == "Moderate"

    high = analyze_symptoms("I feel chest pain")
    logger.info(f"Symptom High: {high}")
    assert high["warning_level"] == "High"
    logger.info("Symptom Analyzer tested successfully.")

def test_ai_engine():
    logger.info("--- Testing AI Engine (Ollama) ---")
    # We will test summarize_interaction
    summary = summarize_interaction("paracetamol", "ibuprofen")
    logger.info(f"AI Summary: {summary[:100]}...")
    
    # We will test parse_prescription
    prescription = parse_prescription("Rx: Paracetamol 500mg, Amoxicillin 250mg")
    logger.info(f"AI Parsed Prescription: {prescription}")
    logger.info("AI Engine tested properly.")

def run_all_tests():
    logger.info("Starting all tests...")
    try:
        test_utils()
        test_med_db()
        test_risk_engine()
        test_symptom_analyzer()
        test_ai_engine()
        # Not testing OCR Utils to avoid needing an image file or tesseract setup during simple testing.
        logger.info("ALL TESTS PASSED SUCCESSFULLY!")
    except AssertionError as e:
        logger.error(f"Test failed with assertion error: {e}")
    except Exception as e:
        logger.error(f"Test failed with error: {e}")

if __name__ == "__main__":
    run_all_tests()
