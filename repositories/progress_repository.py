from decimal import Decimal
from database.dynamodb import db

progress_table = db.get_progress_table()


class ProgressRepository:

    def __init__(self):
        pass

    # ==========================================
    # Create Progress
    # ==========================================

    def create_progress(self, user_id):

        progress = {
            "user_id": user_id,

            "current_level": "LEVEL1",

            "completed_classes": [],

            "unlocked_classes": [
                "CLS101"
            ],

            "completed_levels": [],

            "unlocked_levels": [
                "LEVEL1"
            ],

            "level_exams": {

                "LEVEL1": {
                    "unlocked": False,
                    "completed": False,
                    "score": 0,
                    "percentage": Decimal("0")
                },

                "LEVEL2": {
                    "unlocked": False,
                    "completed": False,
                    "score": 0,
                    "percentage": Decimal("0")
                },

                "LEVEL3": {
                    "unlocked": False,
                    "completed": False,
                    "score": 0,
                    "percentage": Decimal("0")
                },

                "LEVEL4": {
                    "unlocked": False,
                    "completed": False,
                    "score": 0,
                    "percentage": Decimal("0")
                }

            }

        }

        progress_table.put_item(Item=progress)

    # ==========================================
    # Get Progress
    # ==========================================

    def get_progress(self, user_id):

        response = progress_table.get_item(
            Key={
                "user_id": user_id
            }
        )

        progress = response.get("Item")

        if not progress:
            return None

        if "current_level" not in progress:
            progress["current_level"] = "LEVEL1"
            self.update_progress(progress)

        return progress

    # ==========================================
    # Update Progress
    # ==========================================

    def update_progress(self, progress):

        progress_table.put_item(
            Item=progress
        )

    # ==========================================
    # Complete Class
    # ==========================================

    def complete_class(self, user_id, class_id):

        progress = self.get_progress(user_id)

        if not progress:
            return None

        if class_id not in progress["completed_classes"]:
            progress["completed_classes"].append(class_id)

        self.update_progress(progress)

        return progress

    # ==========================================
    # Unlock Class
    # ==========================================

    def unlock_class(self, user_id, class_id):

        progress = self.get_progress(user_id)

        if not progress:
            return None

        if class_id not in progress["unlocked_classes"]:
            progress["unlocked_classes"].append(class_id)

        self.update_progress(progress)

        return progress

    # ==========================================
    # Unlock Level Exam
    # ==========================================

    def unlock_level_exam(self, user_id, level_id):

        progress = self.get_progress(user_id)

        if not progress:
            return None

        progress["level_exams"][level_id]["unlocked"] = True

        self.update_progress(progress)

        return progress

    # ==========================================
    # Save Exam Result
    # ==========================================

    def save_exam_result(
        self,
        user_id,
        level_id,
        score,
        percentage,
        passed
    ):

        progress = self.get_progress(user_id)

        if not progress:
            return None

        progress["level_exams"][level_id]["score"] = int(score)

        progress["level_exams"][level_id]["percentage"] = Decimal(str(percentage))

        progress["level_exams"][level_id]["completed"] = bool(passed)

        self.update_progress(progress)

        return progress

    # ==========================================
    # Unlock Level
    # ==========================================

    def unlock_level(self, user_id, level_id):

        progress = self.get_progress(user_id)

        if not progress:
            return None

        if level_id not in progress["unlocked_levels"]:
            progress["unlocked_levels"].append(level_id)

        progress["current_level"] = level_id

        self.update_progress(progress)

        return progress

    # ==========================================
    # Complete Level
    # ==========================================

    def complete_level(self, user_id, level_id):

        progress = self.get_progress(user_id)

        if not progress:
            return None

        if level_id not in progress["completed_levels"]:
            progress["completed_levels"].append(level_id)

        self.update_progress(progress)

        return progress

    # ==========================================
    # Update Current Level
    # ==========================================

    def update_current_level(self, user_id, level_id):

        progress = self.get_progress(user_id)

        if not progress:
            return None

        progress["current_level"] = level_id

        self.update_progress(progress)

        return progress