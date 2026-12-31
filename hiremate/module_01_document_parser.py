from langchain_community.document_loaders import PyPDFLoader
import warnings
warnings.filterwarnings("ignore")


def load_documents(resume_path,jd_path):
    
    resume = PyPDFLoader(resume_path).load()
    jd = PyPDFLoader(jd_path).load()

    resume_text = "\n".join(page.page_content for page in resume)

    jd_text = "\n".join(page.page_content for page in jd)

    doc = f"""Resume_content:\n
    {resume_text}


    job_description \n
    {jd_text}"""
    
    return doc
    

