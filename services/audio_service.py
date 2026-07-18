import uuid

from repositories.user_repository import UserRepository
from utils.s3 import s3


class AudioService:

    def __init__(self):
        self.user_repository = UserRepository()

    async def upload_audio(self, user_id, audio):

        extension = audio.filename.split(".")[-1]

        object_key = (
            f"introductions/{user_id}_{uuid.uuid4()}.{extension}"
        )

        # Upload to S3
        s3.upload_file(audio, object_key)

        print("✅ Uploaded to S3")

        # Generate URL
        audio_url = s3.generate_presigned_url(object_key)

        print("Generated URL:", audio_url)

        # Update DynamoDB
        response = self.user_repository.update_intro_audio(
            user_id=user_id,
            audio_url=audio_url
        )

        print("Update Response:", response)

        return audio_url