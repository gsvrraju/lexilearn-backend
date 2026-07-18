from pydantic import BaseModel


# =====================================
# Level Schema
# =====================================

class Level(BaseModel):

    level_id: str

    total_classes: int


# =====================================
# Class Schema
# =====================================

class LearningClass(BaseModel):

    class_id: str

    level_id: str

    class_number: int

    title: str

    duration: int

    video_key: str


# =====================================
# Complete Class Request
# =====================================

class CompleteClassRequest(BaseModel):

    user_id: str

    class_id: str


# =====================================
# Dashboard Response
# =====================================

class DashboardResponse(BaseModel):

    current_level: str

    current_class: str

    completed_classes: int

    total_score: int

    progress: int