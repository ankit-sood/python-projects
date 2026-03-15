from app.llm.llm_client import get_llm
from app.llm.prompts import JOB_DESCRIPTION_EXTRACTION_PROMPT
from app.models.job_model import JobDescription
from app.utils.json_util import extract_json

def parse_job_description(job_text: str) -> JobDescription:
    llm = get_llm()

    prompt = JOB_DESCRIPTION_EXTRACTION_PROMPT.format(job_text=job_text)

    response = llm.invoke(prompt)

    data = extract_json(response)

    job = JobDescription(**data)

    return job
