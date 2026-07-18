import os
import sys
import boto3

# Add project root to Python path
sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from config import settings
from database.dynamodb import db


# --------------------------
# AWS Clients
# --------------------------

s3 = boto3.client(
    "s3",
    region_name=settings.AWS_REGION,
    aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
    aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY
)

bucket_name = settings.S3_BUCKET_NAME

levels_table = db.get_levels_table()
classes_table = db.get_classes_table()


# --------------------------
# Read Level Folders
# --------------------------

response = s3.list_objects_v2(
    Bucket=bucket_name,
    Prefix="videos/",
    Delimiter="/"
)

level_folders = response.get("CommonPrefixes", [])

print(f"\nFound {len(level_folders)} Levels\n")


# --------------------------
# Process Each Level
# --------------------------

for index, folder in enumerate(level_folders, start=1):

    level_path = folder["Prefix"]          # videos/level1/
    level_name = level_path.split("/")[1]  # level1

    print(f"\nProcessing {level_name}...")

    videos = s3.list_objects_v2(
        Bucket=bucket_name,
        Prefix=level_path
    )

    if "Contents" not in videos:
        continue

    class_number = 1

    total_classes = 0

    # --------------------------
    # Insert Classes
    # --------------------------

    for video in videos["Contents"]:

        key = video["Key"]

        if key.endswith("/"):
            continue

        filename = os.path.basename(key)

        title = os.path.splitext(filename)[0]

        class_id = f"CLS{index}{class_number:02d}"

        existing = classes_table.get_item(
            Key={
                "class_id": class_id
            }
        )

        if "Item" not in existing:

            classes_table.put_item(
                Item={
                    "class_id": class_id,
                    "level_id": level_name.upper(),
                    "class_number": class_number,
                    "title": title,
                    "video_key": key,
                    "duration": 0
                }
            )

            print(f"Inserted {class_id}")

        total_classes += 1
        class_number += 1

    # --------------------------
    # Insert Level
    # --------------------------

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
                "total_classes": total_classes,
                "is_active": index == 1
            }
        )

        print(f"Created {level_id}")
    else:
        print(f"{level_id} already exists")

print("\n✅ Learning data seeded successfully.")