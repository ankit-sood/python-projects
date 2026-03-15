RESUME_EXTRACTION_PROMPT = """
You are an expert resume parser.

Extract the following information from the resume text and return JSON.

Fields:
- name
- email
- phone
- summary
- skills (list)
- education (list of objects: degree, institution, year)
- experience (list of objects: company, role, duration, description)
- projects (list of objects: name, description, technologies)

Resume text:
{resume_text}

Return ONLY valid JSON. Do not wrap it in markdown.
"""

JOB_DESCRIPTION_EXTRACTION_PROMPT = """
You are an expert at analyzing job descriptions.

Extract the following information from the job posting and return JSON.

Fields:
- title
- company
- required_skills
- responsibilities
- qualifications
- keywords (important ATS keywords)

Job description:
{job_text}

Return ONLY valid JSON. Do not wrap it in markdown.
"""

RESUME_TAILORING_PROMPT = """
You are an expert resume writer and ATS optimization specialist.

Your task is to rewrite the candidate's resume so it matches the target job description.

Instructions:
- Highlight skills that match the job.
- Rewrite experience bullets to emphasize relevant achievements.
- Include keywords from the job description.
- Ensure the resume is ATS friendly.
- Keep the content truthful and professional.

Candidate Resume Data:
{resume}

Job Description Data:
{job}

Return the optimized resume in JSON format with fields:

name: String value
email: String value
phone: String value
summary: String value
skills: Array of strings
education: Array of objects: degree, institution, year
experience: Array of objects: company, role, duration, description
projects: Array of objects: name, description, technologies

**Return ONLY valid JSON. Do not wrap it in markdown**.
"""

ATS_IMPROVEMENT_PROMPT = """
You are an ATS optimization expert.

Resume:
{resume}

Job Description:
{job}

ATS Analysis:
{ats}

Improve the resume by:
- Adding missing keywords
- Improving skill descriptions
- Making experience more relevant

Return updated resume JSON.
"""