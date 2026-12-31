from module_01_document_parser import load_documents
from module_02_prompts import get_ats_prompt
from module_03_llm_connection import llm_response

docs = load_documents("Danish_AIML_Resume.pdf","ML Engineer Fresher JD.pdf")

SYSTEM_PROMPT = get_ats_prompt()
response = llm_response(docs,SYSTEM_PROMPT)

print(response)

