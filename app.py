import streamlit as st
from PIL import Image
import json

from med_db import find_medicine, get_interactions, get_side_effects, medicine_db
from ocr_utils import extract_text_from_image
from ai_engine import summarize_interaction, parse_prescription, explain_symptoms
from symptom import analyze_symptoms
from risk_engine import calculate_risk_score
from utils import get_logger

logger = get_logger(__name__)

st.set_page_config(page_title="MedSafe AI", layout="wide", page_icon="💊")

# Disclaimer
st.markdown("""
<div style='background-color: #ffcccc; padding: 10px; border-radius: 5px;'>
    <strong>Disclaimer:</strong> MedSafe AI provides educational health information only and does not replace professional medical advice.
    It does not provide diagnosis, prescriptions, or treatment instructions. Always consult a certified medical professional for health concerns.
</div>
""", unsafe_allow_html=True)

st.title("MedSafe AI - Healthcare Safety Platform")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "💊 Medicine Interaction Checker",
    "📄 Prescription OCR",
    "🩺 Symptom & Doubt Solver",
    "⚠️ Side Effect Monitor",
    "🚨 Emergency Risk Predictor"
])

with tab1:
    st.header("Medicine Interaction Checker")
    st.write("Enter two medicine names to check for potential interactions and get an AI-generated explanation.")
    col1, col2 = st.columns(2)
    with col1:
        med_a = st.text_input("Medicine 1")
    with col2:
        med_b = st.text_input("Medicine 2")
        
    if st.button("Check Interactions"):
        if med_a and med_b:
            interactions_a = get_interactions(med_a)
            if med_b.lower() in [i.lower() for i in interactions_a] or \
               med_a.lower() in [i.lower() for i in get_interactions(med_b)]:
                st.warning(f"⚠️ Potential interaction detected between {med_a} and {med_b} based on local database.")
            else:
                st.success(f"No direct interactions found in local database between {med_a} and {med_b}.")
            
            with st.spinner("Generating AI explanation..."):
                explanation = summarize_interaction(med_a, med_b)
                st.info("🤖 AI Insight:")
                st.write(explanation)
        else:
            st.error("Please enter both medicine names.")

with tab2:
    st.header("Prescription OCR")
    st.write("Upload a prescription image to extract medicine names.")
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Prescription", use_container_width=True)
        
        if st.button("Extract Text"):
            with st.spinner("Running OCR..."):
                ocr_text = extract_text_from_image(image)
                with st.expander("Raw OCR Text"):
                    st.text(ocr_text)
                    
            with st.spinner("Parsing format using AI..."):
                parsed_json = parse_prescription(ocr_text)
                st.subheader("Extracted Medicines")
                try:
                    medicines_data = json.loads(parsed_json)
                    st.json(medicines_data)
                except Exception as e:
                    st.error("Failed to parse JSON. Raw output:")
                    st.code(parsed_json)

with tab3:
    st.header("Symptom & Doubt Solver")
    symptom_input = st.text_area("Describe your symptoms:")
    if st.button("Analyze Symptoms"):
        if symptom_input:
            analysis = analyze_symptoms(symptom_input)
            st.subheader("Rule-Based Guidance")
            for guidance_item in analysis["guidance"]:
                st.write("- " + guidance_item)
            
            level = analysis["warning_level"]
            if level == "High":
                st.error("Warning Level: High")
            elif level == "Moderate":
                st.warning("Warning Level: Moderate")
            else:
                st.success("Warning Level: Low")
                
            with st.spinner("Generating AI Guidance..."):
                ai_guidance = explain_symptoms(symptom_input)
                st.info("🤖 AI Guidance:")
                st.write(ai_guidance)
        else:
            st.error("Please enter your symptoms.")

with tab4:
    st.header("Side Effect Monitor")
    st.write("Check if your recent symptoms could be side effects of a medicine.")
    med_input_se = st.selectbox("Select Medicine", [""] + list(medicine_db.keys()))
    symptoms_experienced = st.text_input("Symptoms experienced (comma separated):")
    
    if st.button("Check Side Effects"):
        if med_input_se and symptoms_experienced:
            known_side_effects = get_side_effects(med_input_se)
            user_symptoms = [s.strip().lower() for s in symptoms_experienced.split(",")]
            matches = [s for s in user_symptoms if s in [kse.lower() for kse in known_side_effects]]
            
            with st.expander("Known side effects for " + med_input_se):
                st.write(", ".join(known_side_effects) if known_side_effects else "No side effects listed.")
            
            if matches:
                st.warning(f"⚠️ Matches found! The following symptoms might be side effects of {med_input_se}: {', '.join(matches)}")
            else:
                st.success("No direct matches found between your symptoms and the known side effects of this medicine.")
        else:
            st.error("Please select a medicine and enter symptoms.")

with tab5:
    st.header("Emergency Risk Predictor")
    st.write("Calculate a simplistic risk score based on demographic and health input.")
    
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=0, max_value=120, value=30)
    with col2:
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        
    meds_input_risk = st.text_input("Medicines currently taking (comma separated):")
    symp_input_risk = st.text_input("Current symptoms (comma separated):")
    se_input_risk = st.text_input("Identified Side Effects (comma separated):")
    
    if st.button("Calculate Risk Score"):
        meds_list = [m.strip() for m in meds_input_risk.split(",")] if meds_input_risk else []
        symp_list = [s.strip() for s in symp_input_risk.split(",")] if symp_input_risk else []
        se_list = [s.strip() for s in se_input_risk.split(",")] if se_input_risk else []
        
        result = calculate_risk_score(symp_list, meds_list, se_list, age, gender)
        
        st.subheader("Risk Analysis Result")
        st.metric(label="Risk Score", value=f"{result['risk_score']}%")
        
        if result['risk_level'] == "High":
             st.error(f"Level: {result['risk_level']}")
        elif result['risk_level'] == "Moderate":
             st.warning(f"Level: {result['risk_level']}")
        else:
             st.success(f"Level: {result['risk_level']}")
             
        st.write(f"**Recommendation:** {result['recommendation']}")
