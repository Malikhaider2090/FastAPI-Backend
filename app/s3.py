import boto3
from botocore.exceptions import ClientError
from fastapi import HTTPException, UploadFile
from decouple import config
import magic
import uuid

s3_client = boto3.client(
    's3',
    aws_access_key_id=config('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=config('AWS_SECRET_ACCESS_KEY'),
    region_name=config('AWS_REGION')
)

BUCKET_NAME = config('AWS_S3_BUCKET')
ALLOWED_MIME_TYPES = [
    'image/jpeg', 'image/png', 'image/gif',
    'application/pdf',
    'application/msword',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
]
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

async def upload_file(file: UploadFile) -> dict:
    """Upload a file to S3 and return its details"""
    # Read file content
    content = await file.read()
    
    # Verify file size
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File size exceeds maximum limit of {MAX_FILE_SIZE/1024/1024}MB"
        )
    
    # Verify file type
    mime_type = magic.from_buffer(content, mime=True)
    if mime_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"File type {mime_type} not allowed"
        )
    
    # Generate unique S3 key
    file_extension = file.filename.split('.')[-1]
    s3_key = f"uploads/{uuid.uuid4()}.{file_extension}"
    
    try:
        # Upload to S3
        s3_client.put_object(
            Bucket=BUCKET_NAME,
            Key=s3_key,
            Body=content,
            ContentType=mime_type
        )
        
        return {
            "filename": file.filename,
            "s3_key": s3_key,
            "content_type": mime_type,
            "size": len(content)
        }
    except ClientError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to upload file: {str(e)}"
        )

def get_file_url(s3_key: str, expires_in: int = 3600) -> str:
    """Generate a presigned URL for file download"""
    try:
        url = s3_client.generate_presigned_url(
            'get_object',
            Params={
                'Bucket': BUCKET_NAME,
                'Key': s3_key
            },
            ExpiresIn=expires_in
        )
        return url
    except ClientError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate file URL: {str(e)}"
        )

def delete_file(s3_key: str):
    """Delete a file from S3"""
    try:
        s3_client.delete_object(
            Bucket=BUCKET_NAME,
            Key=s3_key
        )
    except ClientError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to delete file: {str(e)}"
        )
