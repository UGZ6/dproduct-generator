import boto3
from botocore.client import Config
from typing import Optional

class R2StorageManager:
    """
    A manager class for interacting with Cloudflare R2 (S3-compatible) Object Storage.
    This class uses boto3 and is designed to be easily swappable with other S3-compatible
    services like AWS S3 or Google Cloud Storage (with minor config changes).
    """

    def __init__(self, endpoint_url: str, access_key_id: str, secret_access_key: str, bucket_name: str):
        """
        Initializes the R2StorageManager.

        Args:
            endpoint_url: The R2 endpoint URL (e.g., https://<ACCOUNT_ID>.r2.cloudflarestorage.com).
            access_key_id: The R2 access key ID.
            secret_access_key: The R2 secret access key.
            bucket_name: The name of the R2 bucket.
        """
        self.bucket_name = bucket_name
        self.session = boto3.session.Session()
        self.s3_client = self.session.client(
            service_name='s3',
            endpoint_url=endpoint_url,
            aws_access_key_id=access_key_id,
            aws_secret_access_key=secret_access_key,
            config=Config(signature_version='s3v4')
        )

    def upload_file(self, file_path: str, object_name: str) -> bool:
        """
        Uploads a file to the R2 bucket.

        Args:
            file_path: The path to the local file to upload.
            object_name: The desired name of the object in the bucket (e.g., 'products/icon_pack_1/file.svg').

        Returns:
            True if the file was successfully uploaded, False otherwise.
        """
        try:
            self.s3_client.upload_file(file_path, self.bucket_name, object_name)
            return True
        except Exception as e:
            print(f"Error uploading file {file_path} to {object_name}: {e}")
            return False

    def get_presigned_url(self, object_name: str, expiration: int = 3600) -> Optional[str]:
        """
        Generates a pre-signed URL for downloading an object.
        This URL provides temporary access to the file without making it public.

        Args:
            object_name: The object key in the bucket.
            expiration: The expiration time of the URL in seconds (default is 1 hour).

        Returns:
            The pre-signed URL string, or None if an error occurred.
        """
        try:
            url = self.s3_client.generate_presigned_url(
                ClientMethod='get_object',
                Params={
                    'Bucket': self.bucket_name,
                    'Key': object_name
                },
                ExpiresIn=expiration
            )
            return url
        except Exception as e:
            print(f"Error generating presigned URL for {object_name}: {e}")
            return None

    def delete_object(self, object_name: str) -> bool:
        """
        Deletes an object from the R2 bucket.

        Args:
            object_name: The object key in the bucket.

        Returns:
            True if the object was successfully deleted, False otherwise.
        """
        try:
            self.s3_client.delete_object(Bucket=self.bucket_name, Key=object_name)
            return True
        except Exception as e:
            print(f"Error deleting object {object_name}: {e}")
            return False

# Example usage (requires environment variables or configuration file)
# from dotenv import load_dotenv
# import os
# load_dotenv()
#
# manager = R2StorageManager(
#     endpoint_url=os.getenv("R2_ENDPOINT_URL"),
#     access_key_id=os.getenv("R2_ACCESS_KEY_ID"),
#     secret_access_key=os.getenv("R2_SECRET_ACCESS_KEY"),
#     bucket_name=os.getenv("R2_BUCKET_NAME")
# )
#
# # To test:
# # with open("test_file.txt", "w") as f:
# #     f.write("Hello, R2!")
# #
# # # Create a dummy file for testing
# # import os
# # if not os.path.exists("test_file.txt"):
# #     with open("test_file.txt", "w") as f:
# #         f.write("Hello, R2!")
# #
# # if manager.upload_file("test_file.txt", "test/test_file.txt"):
# #     print("Upload successful.")
# #     url = manager.get_presigned_url("test/test_file.txt")
# #     print(f"Presigned URL: {url}")
# #     manager.delete_object("test/test_file.txt")
# #     print("Deletion successful.")
# #
# # os.remove("test_file.txt") # Clean up dummy file

