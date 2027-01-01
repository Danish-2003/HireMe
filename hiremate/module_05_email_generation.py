from module_02_prompts import get_email_prompt,get_ats_prompt
from module_03_llm_connection import llm_response,email_response
from module_01_document_parser import load_documents


docs = load_documents(
    "Md_Kashif_Resume (1).pdf","ML Engineer Fresher JD.pdf"
)

def generate_email():
    SYSTEM_PROMPT = get_ats_prompt()
    response = llm_response(docs,SYSTEM_PROMPT)

    SYSTEM_PROMPT_EMAIL = get_email_prompt()
    generate_email = email_response(response,SYSTEM_PROMPT_EMAIL)
    
    return generate_email
