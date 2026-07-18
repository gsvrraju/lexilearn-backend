from fastapi import APIRouter

from services.learning_service import LearningService

router = APIRouter(
    prefix="/learning",
    tags=["Learning"]
)

learning_service = LearningService()


# ==========================================
# Get All Levels
# ==========================================

@router.get("/levels")
def get_levels():
    return learning_service.get_levels()


# ==========================================
# Get Classes of Level
# ==========================================

@router.get("/{level_id}/classes/{user_id}")
def get_classes(level_id: str, user_id: str):

    return learning_service.get_classes_by_level(
        level_id,
        user_id
    )


# ==========================================
# Get User Progress
# ==========================================

@router.get("/progress/{user_id}")
def get_progress(user_id: str):

    return learning_service.get_progress(user_id)


# ==========================================
# Get Video
# ==========================================

@router.get("/video/{class_id}")
def get_video(class_id: str):

    return learning_service.get_video(class_id)


# ==========================================
# Sync S3 Videos
# ==========================================

@router.post("/sync")
def sync_learning():

    return learning_service.sync_learning_data()