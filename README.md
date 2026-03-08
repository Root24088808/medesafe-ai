# MedSafe AI

An AI-assisted healthcare safety platform that helps users:
- Detect drug-drug interactions
- Extract medicines from prescription images using OCR
- Provide symptom guidance and health awareness tips
- Monitor medicine side effects
- Predict emergency risk level based on symptoms and medicines

**Disclaimer: MedSafe AI provides educational health information only and does not replace professional medical advice. It does not provide diagnosis, prescriptions, or treatment instructions.**

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv medsafe_env
   medsafe_env\Scripts\activate   # Windows
   # source medsafe_env/bin/activate # Mac/Linux
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Install Tesseract OCR on your system and modify the path if needed in `ocr_utils.py`.
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Architecture

- `app.py`: Main Streamlit dashboard with tabs.
- `med_db.py`: Medicine database and interaction/side-effect metadata.
- `ocr_utils.py`: Optical character recognition functions using Tesseract.
- `ai_engine.py`: Ollama LLaMA3 integration for explanations.
- `symptom.py`: Rule-based symptom guidance mapping.
- `risk_engine.py`: Emergency risk prediction mapping.
- `utils.py`: Common helper functions.
