import pdfplumber

from app.llm.llm_client import get_llm
from app.llm.prompts import RESUME_EXTRACTION_PROMPT
from app.models.resume_model import Resume
from app.utils.json_util import extract_json

def parse_resume(pdf_path: str) -> Resume:
    text = extract_text_from_pdf(pdf_path)
    llm = get_llm()
    prompt = RESUME_EXTRACTION_PROMPT.format(resume_text=text)
    response = llm.invoke(prompt)
    data = extract_json(response)
    resume = Resume(**data)
    return resume

def extract_text_from_pdf(pdf_path: str) -> str:
    full_text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                full_text += text + "\n"

    return full_text