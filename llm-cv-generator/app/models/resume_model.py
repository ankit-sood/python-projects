from pydantic import BaseModel
from typing import List, Optional


class Education(BaseModel):
    degree: Optional[str]
    institution: Optional[str]
    year: Optional[str]


class Experience(BaseModel):
    company: Optional[str]
    role: Optional[str]
    duration: Optional[str]
    description: Optional[str]


class Project(BaseModel):
    name: Optional[str]
    description: Optional[str]
    technologies: Optional[List[str]]


class Resume(BaseModel):
    name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    summary: Optional[str]
    skills: List[str] = []
    education: List[Education] = []
    experience: List[Experience] = []
    projects: List[Project] = []