from database.dynamodb import db
from boto3.dynamodb.conditions import Key


class UserRepository:

    def __init__(self):
        self.users_table = db.get_users_table()

    # ----------------------------
    # Create User
    # ----------------------------

    def create_user(self, user_data: dict):

        self.users_table.put_item(
            Item=user_data
        )

        return True

    # ----------------------------
    # Find User By Email
    # ----------------------------

    def get_user_by_email(self, email: str):

        response = self.users_table.query(

            IndexName="EmailIndex",

            KeyConditionExpression=Key("email").eq(email)

        )

        items = response.get("Items")

        if items:

            return items[0]

        return None

    # ----------------------------
    # Find User By ID
    # ----------------------------

    def get_user_by_id(self, user_id: str):

        response = self.users_table.get_item(

            Key={

                "user_id": user_id

            }

        )

        return response.get("Item")
    # ----------------------------
    # Update Intro Audio URL
    # ----------------------------

    def update_intro_audio(self, user_id: str, audio_url: str):

        print("====================================")
        print("Updating User :", user_id)
        print("Audio URL :", audio_url)

        response = self.users_table.update_item(
            Key={
                "user_id": user_id
            },
            UpdateExpression="SET voice_sample_url = :audio",
            ExpressionAttributeValues={
                ":audio": audio_url
            },
            ReturnValues="ALL_NEW"
        )

        print(response)

        return response