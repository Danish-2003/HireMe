from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser,StrOutputParser
from module_02_prompts import get_ats_prompt,get_email_prompt
import json
from langchain_core.globals import set_llm_cache
from langchain_community.cache import SQLiteCache

import warnings

load_dotenv()

warnings.filterwarnings("ignore") 


set_llm_cache(
    SQLiteCache(database_path="langchain_cache.db")
)
SYSTEM_PROMPT = get_ats_prompt()



def llm_response(doc,SYSTEM_PROMPT):
    
    llm = ChatGroq(
    model='openai/gpt-oss-20b',
        temperature=0.2,
        max_tokens=7096,
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system",SYSTEM_PROMPT),
        ("human",doc)
    ])

    chain = prompt| llm | JsonOutputParser()


    response = chain.invoke({})

    result = json.dumps(response, indent=2)
    result = json.loads(result)
    
    return result

SYSTEM_PROMPT_EMAIL = get_email_prompt()
   
def email_response(response,SYSTEM_PROMPT_EMAIL):
    
    llm = ChatGroq(
    model='openai/gpt-oss-20b',
        temperature=0.2,
        max_tokens=7096,
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system",SYSTEM_PROMPT_EMAIL),
        ("human","{ats_report}")
    ])

    chain = prompt| llm | StrOutputParser()
    
    response = chain.invoke({
        "ats_report":json.dumps(response,indent=2)
    })
    
    return response