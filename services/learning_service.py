import os

from repositories.learning_repository import LearningRepository
from utils.s3 import s3
from database.dynamodb import db

levels_table = db.get_levels_table()
classes_table = db.get_classes_table()


class LearningService:

    def __init__(self):
        self.learning_repository = LearningRepository()

    # ==========================================
    # Get All Levels
    # ==========================================

    def get_levels(self):
        return self.learning_repository.get_levels()

    # ==========================================
    # Get Classes By Level
    # ==========================================

    def get_classes_by_level(self, level_id, user_id):

        return self.learning_repository.get_classes_with_progress(
            level_id,
            user_id
        )

    # ==========================================
    # Get Progress
    # ==========================================

    def get_progress(self, user_id):
        return self.learning_repository.get_progress(user_id)

    # ==========================================
    # Get Video
    # ==========================================

    def get_video(self, class_id):

        class_data = self.learning_repository.get_class_by_id(class_id)

        if not class_data:
            return {
                "success": False,
                "message": "Class not found"
            }

        video_url = s3.generate_presigned_url(
            class_data["video_key"]
        )

        class_data["video_url"] = video_url

        return {
            "success": True,
            "data": class_data
        }

    # ==========================================
    # Sync S3 Videos
    # ==========================================

    def sync_learning_data(self):

        response = s3.client.list_objects_v2(
            Bucket=s3.bucket_name,
            Prefix="videos/",
            Delimiter="/"
        )

        folders = response.get("CommonPrefixes", [])

        total_levels = 0
        total_classes = 0

        print("\n========== STARTING SYNC ==========\n")

        for index, folder in enumerate(folders, start=1):

            level_path = folder["Prefix"]
            level_name = level_path.split("/")[1]

            print(f"\nScanning {level_name}")

            videos = s3.client.list_objects_v2(
                Bucket=s3.bucket_name,
                Prefix=level_path
            )

            if "Contents" not in videos:
                continue

            class_number = 1

            for video in videos["Contents"]:

                key = video["Key"]

                if key.endswith("/"):
                    continue

                filename = os.path.basename(key)
                title = os.path.splitext(filename)[0]

                print("--------------------------------")
                print("Video Key :", key)
                print("Filename  :", filename)
                print("Title     :", title)

                class_id = f"CLS{index}{class_number:02d}"

                item = {
                    "class_id": class_id,
                    "level_id": level_name.upper(),
                    "class_number": class_number,
                    "title": title,
                    "video_key": key,
                    "duration": 0
                }

                existing = classes_table.get_item(
                    Key={
                        "class_id": class_id
                    }
                )

                if "Item" not in existing:

                    classes_table.put_item(Item=item)

                    print(f"Inserted {class_id}")

                    total_classes += 1

                else:

                    classes_table.put_item(Item=item)

                    print(f"Updated {class_id}")

                class_number += 1

            level_id = level_name.upper()

            existing_level = levels_table.get_item(
                Key={
                    "level_id": level_id
                }
            )

            if "Item" not in existing_level:

                levels_table.put_item(
                    Item={
                        "level_id": level_id,
                        "level_number": index,
                        "total_classes": class_number - 1,
                        "is_active": index == 1
                    }
                )

                print(f"Created {level_id}")

                total_levels += 1

            else:

                levels_table.update_item(
                    Key={
                        "level_id": level_id
                    },
                    UpdateExpression="SET total_classes=:c",
                    ExpressionAttributeValues={
                        ":c": class_number - 1
                    }
                )

                print(f"Updated {level_id}")

        print("\n========== SYNC COMPLETED ==========\n")

        return {
            "success": True,
            "message": "Learning data synced successfully.",
            "levels_added": total_levels,
            "classes_added": total_classes
        }