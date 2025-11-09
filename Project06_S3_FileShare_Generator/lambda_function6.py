import json
import boto3
import uuid

s3 = boto3.client('s3')
BUCKET = "soham-file-share"

def lambda_handler(event, context):
    file_name = event.get("fileName", str(uuid.uuid4()))
    presigned_url = s3.generate_presigned_url(
        'put_object',
        Params={'Bucket': BUCKET, 'Key': file_name},
        ExpiresIn=3600
    )
    return {
        "statusCode": 200,
        "body": json.dumps({
            "uploadUrl": presigned_url,
            "fileName": file_name
        })
    }

