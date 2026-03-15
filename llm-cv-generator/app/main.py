from app.llm.llm_client import get_llm

from app.extraction.resume_parser import parse_resume
from app.extraction.job_parser import parse_job_description
from app.generation.resume_generator import tailor_resume
from app.generation.template_engine import render_resume
from app.utils.file_utils import markdown_to_pdf
from app.generation.ats_scorer import calculate_ats_score

def main():
    # Read and Parse the PDF Resume in text
    resume = parse_resume("/Users/a0s0f6i/PycharmProjects/llm-cv-generator/data/AnkitSood-PrincipalSoftwareEngineer-11YearsExp.pdf")
    print("\nParsed Resume:\n")
    print(resume.model_dump_json(indent=2))

    # Read and Parse the job description
    with open("/Users/a0s0f6i/PycharmProjects/llm-cv-generator/data/sample_job.txt") as f:
        job_text = f.read()
    job = parse_job_description(job_text)
    print("\nParsed Job Description:\n")
    print(job.model_dump_json(indent=2))

    # Optimize resume based on Job Description
    optimized_resume = tailor_resume(resume, job)

    # Generating markdown file from optimized resume
    markdown_resume = render_resume(optimized_resume)

    # Convert resume from markdown to PDF
    markdown_to_pdf(markdown_resume, "/Users/a0s0f6i/PycharmProjects/llm-cv-generator/output/tailored_resume.pdf")
    print("Tailored resume generated in output folder.")

    # Calculate the ATS score
    ats = calculate_ats_score(optimized_resume, job)
    print("\nATS Score Report\n")
    print(ats.model_dump_json(indent=2))

if __name__ == "__main__":
    main()