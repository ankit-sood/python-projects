from app.llm.llm_client import get_llm
from app.llm.prompts import RESUME_TAILORING_PROMPT
from app.models.resume_model import Resume
from app.utils.json_util import extract_json


def tailor_resume(resume, job):

    llm = get_llm()

    prompt = RESUME_TAILORING_PROMPT.format(
        resume=resume.model_dump_json(),
        job=job.model_dump_json()
    )

    response = llm.invoke(prompt)

    data = extract_json(response)

    optimized_resume = Resume(**data)

    return optimized_resume