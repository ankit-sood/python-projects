from pydantic import BaseModel
from typing import List


class ATSScore(BaseModel):
    score: int
    matched_keywords: List[str]
    missing_keywords: List[str]
    suggestions: List[str]