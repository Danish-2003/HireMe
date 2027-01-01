from module_01_document_parser import load_documents
from module_02_prompts import get_ats_prompt
from module_03_llm_connection import llm_response
from module_05_email_generation import generate_email

docs = load_documents(
    "Md_Kashif_Resume (1).pdf","ML Engineer Fresher JD.pdf"
)

SYSTEM_PROMPT = get_ats_prompt()
response = llm_response(docs,SYSTEM_PROMPT)

email = generate_email()


"""ats 
email generate
resume optimization 
cover letter generator 


"""