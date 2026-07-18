from database.dynamodb import db
from boto3.dynamodb.conditions import Key

questions_table = db.get_questions_table()


class QuestionRepository:

    def __init__(self):
        pass

    # ==========================================
    # Get Questions By Level
    # ==========================================

    def get_questions_by_level(self, level_id):

        response = questions_table.query(
            IndexName="level_id-index",
            KeyConditionExpression=Key("level_id").eq(level_id)
        )

        questions = response.get("Items", [])

        questions = sorted(
            questions,
            key=lambda x: x["question_id"]
        )

        return questions

    # ==========================================
    # Get Question By ID
    # ==========================================

    def get_question_by_id(self, question_id):

        response = questions_table.get_item(
            Key={
                "question_id": question_id
            }
        )

        return response.get("Item")

    # ==========================================
    # Create Question
    # ==========================================

    def create_question(self, question):

        questions_table.put_item(
            Item=question
        )