import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

import boto3

from config import settings
from database.dynamodb import db


# -----------------------------
# AWS S3 Client
# -----------------------------
s3 = boto3.client(
    "s3",
    region_name=settings.AWS_REGION,
    aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
    aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY
)

BUCKET_NAME = settings.S3_BUCKET_NAME

classes_table = db.get_classes_table()


# ---------------------------------------
# Get all level folders automatically
# ---------------------------------------
response = s3.list_objects_v2(
    Bucket=BUCKET_NAME,
    Prefix="videos/",
    Delimiter="/"
)

level_folders = response.get("CommonPrefixes", [])

print(f"\nFound {len(level_folders)} Levels\n")


for folder in level_folders:

    level_path = folder["Prefix"]          # videos/level1/
    level_name = level_path.split("/")[1]  # level1

    print(f"Scanning {level_name}...")

    level_number = level_name.replace("level", "")

    videos = s3.list_objects_v2(
        Bucket=BUCKET_NAME,
        Prefix=level_path
    )

    if "Contents" not in videos:
        continue

    class_number = 1

    for video in videos["Contents"]:

        key = video["Key"]

        # Skip folder
        if key.endswith("/"):
            continue

        filename = os.path.basename(key)

        title = os.path.splitext(filename)[0]

        class_id = f"CLS{level_number}{class_number:02d}"

        # Skip duplicates
        existing = classes_table.get_item(
            Key={
                "class_id": class_id
            }
        )

        if "Item" in existing:
            print(f"{class_id} already exists.")
            class_number += 1
            continue

        item = {

            "class_id": class_id,

            "level_id": level_name.upper(),

            "class_number": class_number,

            "title": title,

            "video_key": key,

            "duration": 0

        }

        classes_table.put_item(Item=item)

        print(f"Inserted {class_id} -> {title}")

        class_number += 1

print("\n✅ All Classes Seeded Successfully")