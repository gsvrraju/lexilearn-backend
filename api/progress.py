from fastapi import APIRouter
from pydantic import BaseModel

from services.progress_service import ProgressService

router = APIRouter(
    prefix="/learning",
    tags=["Progress"]
)

progress_service = ProgressService()


# ==========================================
# Request Models
# ==========================================

class CompleteClassRequest(BaseModel):
    user_id: str





# ==========================================
# Get Progress
# ==========================================

@router.get("/progress/{user_id}")
def get_progress(user_id: str):

    return progress_service.get_progress(user_id)


# ==========================================
# Complete Class
# ==========================================

@router.put("/classes/{class_id}/complete")
def complete_class(
    class_id: str,
    request: CompleteClassRequest
):

    return progress_service.complete_class(
        request.user_id,
        class_id
    )

