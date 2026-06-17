import os, traceback
from dotenv import load_dotenv
load_dotenv()
print('API_KEY_PRESENT=', bool(os.getenv('GEMINI_API_KEY') and os.getenv('GEMINI_API_KEY') != 'your_gemini_api_key_here'))
from ai_service import analyze_resume
sample_resume='Software engineer with Python and JavaScript experience.'
sample_jd='We need a Python developer with REST APIs and SQL.'
try:
    result = analyze_resume(sample_resume, sample_jd)
    print('RESULT=', result)
except Exception:
    traceback.print_exc()
