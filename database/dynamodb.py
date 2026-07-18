import boto3
from config import settings


class DynamoDB:

    def __init__(self):
        """
        Initialize DynamoDB Resource
        """

        self.dynamodb = boto3.resource(
            "dynamodb",
            region_name=settings.AWS_REGION,
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY
        )

        # Tables
        self.users_table = self.dynamodb.Table(settings.USERS_TABLE)
        self.levels_table = self.dynamodb.Table("Levels")
        self.classes_table = self.dynamodb.Table("Classes")
        self.progress_table = self.dynamodb.Table("UserProgress")
        self.questions_table = self.dynamodb.Table("Questions")

    def get_users_table(self):
        return self.users_table

    def get_levels_table(self):
        return self.levels_table

    def get_classes_table(self):
        return self.classes_table

    def get_progress_table(self):
        return self.progress_table

    def get_questions_table(self):
        return self.questions_table

# Singleton Object
db = DynamoDB()