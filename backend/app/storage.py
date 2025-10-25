import boto3
from .settings import settings

s3 = boto3.client(
    "s3",
    endpoint_url=f"http://{settings.MINIO_ENDPOINT}",
    aws_access_key_id=settings.MINIO_ACCESS_KEY,
    aws_secret_access_key=settings.MINIO_SECRET_KEY,
)

def ensure_bucket():
    try:
        s3.create_bucket(Bucket=settings.MINIO_BUCKET)
    except Exception:
        pass

s3_client = s3

def get_object_bytes(key: str) -> bytes:
    obj = s3.get_object(Bucket=settings.MINIO_BUCKET, Key=key)
    return obj["Body"].read()
