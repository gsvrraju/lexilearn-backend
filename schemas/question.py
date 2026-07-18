from typing import List
from pydantic import BaseModel


# ==========================================
# Question Schema
# ==========================================

class Question(BaseModel):

    question_id: str
    level_id: str
    question: str
    options: List[str]
    answer: str


# ==========================================
# Submit Exam
# ==========================================

class SubmitExamRequest(BaseModel):

    user_id: str
    level_id: str
    answers: List[str]