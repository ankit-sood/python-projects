from pydantic import BaseModel
from typing import List


class JobDescription(BaseModel):

    title: str | None = None

    company: str | None = None

    required_skills: List[str] = []

    responsibilities: List[str] = []

    qualifications: List[str] = []

    keywords: List[str] = []