import boto3
from config import settings


class S3Storage:

    def __init__(self):
        """
        Create AWS S3 Client
        """

        self.client = boto3.client(
            "s3",
            region_name=settings.AWS_REGION,
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY
        )

        self.bucket_name = settings.S3_BUCKET_NAME

    # ==========================================
    # Upload File (Video / Audio / Images)
    # ==========================================

    def upload_file(self, file, object_key):
        """
        Upload any file to S3
        """

        self.client.upload_fileobj(
            Fileobj=file.file,
            Bucket=self.bucket_name,
            Key=object_key,
            ExtraArgs={
                "ContentType": file.content_type
            }
        )

        return object_key

    # ==========================================
    # Generate Pre-Signed URL
    # ==========================================

    def generate_presigned_url(self, object_key):
        """
        Generate a temporary URL for a private S3 object.
        """

        url = self.client.generate_presigned_url(
            ClientMethod="get_object",
            Params={
                "Bucket": self.bucket_name,
                "Key": object_key
            },
            ExpiresIn=3600
        )

        return url


s3 = S3Storage()