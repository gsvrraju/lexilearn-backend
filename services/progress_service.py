from repositories.progress_repository import ProgressRepository
from repositories.learning_repository import LearningRepository


class ProgressService:

    def __init__(self):
        self.progress_repository = ProgressRepository()
        self.learning_repository = LearningRepository()

    # ==========================================
    # Create Progress
    # ==========================================

    def create_progress(self, user_id):

        self.progress_repository.create_progress(user_id)

        return {
            "success": True,
            "message": "Progress created successfully."
        }

    # ==========================================
    # Get Progress
    # ==========================================

    def get_progress(self, user_id):

        progress = self.progress_repository.get_progress(user_id)

        if not progress:
            return {
                "success": False,
                "message": "Progress not found."
            }

        return {
            "success": True,
            "data": progress
        }

    # ==========================================
    # Complete Class
    # ==========================================

    def complete_class(self, user_id, class_id):

        progress = self.progress_repository.complete_class(
            user_id,
            class_id
        )

        if not progress:
            return {
                "success": False,
                "message": "Progress not found."
            }

        current_class = self.learning_repository.get_class_by_id(class_id)

        if not current_class:
            return {
                "success": False,
                "message": "Class not found."
            }

        level_id = current_class["level_id"]

        # Unlock next class
        next_class = self.learning_repository.get_next_class(class_id)

        if next_class:
            self.progress_repository.unlock_class(
                user_id,
                next_class["class_id"]
            )

        # Check if level is completed
        total_classes = self.learning_repository.get_total_classes(level_id)

        completed = 0

        classes = self.learning_repository.get_classes_by_level(level_id)

        for cls in classes:
            if cls["class_id"] in progress["completed_classes"]:
                completed += 1

        if completed == total_classes:
            self.progress_repository.unlock_level_exam(
                user_id,
                level_id
            )

        return {
            "success": True,
            "message": "Class completed successfully."
        }

    # ==========================================
    # Submit Exam
    # ==========================================

    def submit_exam(
    self,
    user_id,
    level_id,
    score,
    total,
    percentage,
    passed
    ):

        self.progress_repository.save_exam_result(
            user_id,
            level_id,
            score,
            percentage,
            passed
        )

        if not passed:
            return {
                "success": True,
                "message": "Exam Failed",
                "score": score,
                "total": total,
                "percentage": percentage,
                "passed": False
            }

        # ✅ mark level completed
        self.progress_repository.complete_level(user_id, level_id)

        # ✅ get next level
        next_level = self.learning_repository.get_next_level(level_id)

        if next_level:

            next_level_id = next_level["level_id"]

            # ✅ unlock next level
            self.progress_repository.unlock_level(user_id, next_level_id)

            # 🔥 THIS FIXES YOUR PROBLEM
            self.progress_repository.update_current_level(user_id, next_level_id)

            # unlock first class
            first_class = self.learning_repository.get_first_class(next_level_id)

            if first_class:
                self.progress_repository.unlock_class(
                    user_id,
                    first_class["class_id"]
                )

        return {
            "success": True,
            "message": "Level completed",
            "score": score,
            "total": total,
            "percentage": percentage,
            "passed": True
        }