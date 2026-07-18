from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

from services.question_service import QuestionService

router = APIRouter(
    prefix="/learning",
    tags=["Questions"]
)

question_service = QuestionService()


# ==========================================
# Schemas
# ==========================================

class Answer(BaseModel):
    question_id: str
    selected_answer: str


class SubmitExamRequest(BaseModel):
    user_id: str
    level_id: str
    answers: List[Answer]


# ==========================================
# Get Questions By Level
# ==========================================

@router.get("/questions/{level_id}")
def get_questions(level_id: str):

    return question_service.get_questions_by_level(
        level_id
    )


# ==========================================
# Submit Level Exam
# ==========================================

@router.post("/exam/submit")
def submit_exam(request: SubmitExamRequest):

    answers = [
        {
            "question_id": answer.question_id,
            "selected_answer": answer.selected_answer
        }
        for answer in request.answers
    ]

    return question_service.submit_exam(
        user_id=request.user_id,
        level_id=request.level_id,
        answers=answers
    )