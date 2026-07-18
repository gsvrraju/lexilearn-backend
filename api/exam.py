from fastapi import APIRouter

from schemas.exam import SubmitExamRequest
from services.exam_service import ExamService

router = APIRouter(
    prefix="/learning",
    tags=["Questions"]
)

exam_service = ExamService()


# ==========================================
# Submit Exam
# ==========================================

@router.post("/exam/submit")
def submit_exam(request: SubmitExamRequest):

    return exam_service.submit_exam(request)