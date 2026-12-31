from module_01_document_parser import load_documents
from module_02_prompts import get_ats_prompt
from module_03_llm_connection import llm_response
import json

docs = load_documents("Danish_AIML_Resume.pdf","ML Engineer Fresher JD.pdf")

SYSTEM_PROMPT = get_ats_prompt()
response = llm_response(docs,SYSTEM_PROMPT)

phone = response['resume']['contact']['phone']
print(f"phone number is {phone}")

def get_ats(response):
    score = response.get('ats_score','N/A')
    
    return score
    

ats = get_ats(response)
print(f"The ATS Score is : {ats}")
