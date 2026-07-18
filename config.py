import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    APP_NAME = os.getenv("APP_NAME")
    APP_VERSION = os.getenv("APP_VERSION")

    AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
    AWS_REGION = os.getenv("AWS_REGION")

    USERS_TABLE = os.getenv("USERS_TABLE")
    LEVELS_TABLE = os.getenv("LEVELS_TABLE")
    CLASSES_TABLE = os.getenv("CLASSES_TABLE")
    USER_PROGRESS_TABLE = os.getenv("USER_PROGRESS_TABLE")

    # S3
    S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

settings = Settings()