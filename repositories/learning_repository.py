from database.dynamodb import db
from boto3.dynamodb.conditions import Key

levels_table = db.get_levels_table()
classes_table = db.get_classes_table()
progress_table = db.get_progress_table()


class LearningRepository:

    def __init__(self):
        pass

    # ==========================================
    # Get All Levels
    # ==========================================

    def get_levels(self):

        response = levels_table.scan()

        levels = response.get("Items", [])

        levels = sorted(
            levels,
            key=lambda x: int(x["level_number"])
        )

        return levels

    # ==========================================
    # Get Classes By Level
    # ==========================================

    def get_classes_by_level(self, level_id):

        response = classes_table.query(
            IndexName="level_id-index",
            KeyConditionExpression=Key("level_id").eq(level_id)
        )

        classes = response.get("Items", [])

        classes = sorted(
            classes,
            key=lambda x: int(x["class_number"])
        )

        return classes

    # ==========================================
    # Get Classes With User Progress
    # ==========================================

    def get_classes_with_progress(self, level_id, user_id):

        classes = self.get_classes_by_level(level_id)

        progress_response = progress_table.get_item(
            Key={
                "user_id": user_id
            }
        )

        progress = progress_response.get("Item", {})

        completed_classes = progress.get(
            "completed_classes",
            []
        )

        unlocked_classes = progress.get(
            "unlocked_classes",
            []
        )

        merged_classes = []

        for cls in classes:

            merged_classes.append({

                "class_id": cls["class_id"],

                "level_id": cls["level_id"],

                "class_number": cls["class_number"],

                "title": cls.get(
                    "title",
                    ""
                ),

                "description": cls.get(
                    "description",
                    ""
                ),

                "video_key": cls.get(
                    "video_key",
                    ""
                ),

                "duration": cls.get(
                    "duration",
                    0
                ),

                "is_completed": cls["class_id"] in completed_classes,

                "is_unlocked": cls["class_id"] in unlocked_classes

            })

        return merged_classes

    # ==========================================
    # Get Progress
    # ==========================================

    def get_progress(self, user_id):

        response = progress_table.get_item(
            Key={
                "user_id": user_id
            }
        )

        return response.get("Item")

    # ==========================================
    # Get Class By ID
    # ==========================================

    def get_class_by_id(self, class_id):

        response = classes_table.get_item(
            Key={
                "class_id": class_id
            }
        )

        return response.get("Item")

    # ==========================================
    # Get Total Classes In Level
    # ==========================================

    def get_total_classes(self, level_id):

        classes = self.get_classes_by_level(level_id)

        return len(classes)

    # ==========================================
    # Get First Class Of Level
    # ==========================================

    def get_first_class(self, level_id):

        classes = self.get_classes_by_level(level_id)

        if not classes:
            return None

        return classes[0]

    # ==========================================
    # Get Next Class
    # ==========================================

    def get_next_class(self, class_id):

        current_class = self.get_class_by_id(class_id)

        if not current_class:
            return None

        level_id = current_class["level_id"]

        current_number = int(
            current_class["class_number"]
        )

        classes = self.get_classes_by_level(level_id)

        for cls in classes:

            if int(cls["class_number"]) == current_number + 1:
                return cls

        return None

    # ==========================================
    # Get Next Level
    # ==========================================

    def get_next_level(self, level_id):

        levels = self.get_levels()

        for index, level in enumerate(levels):

            if level["level_id"] == level_id:

                if index + 1 < len(levels):
                    return levels[index + 1]

        return None