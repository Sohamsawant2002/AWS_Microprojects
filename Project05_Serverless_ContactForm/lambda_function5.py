import json
import boto3

ses = boto3.client('ses', region_name='ap-south-1')  # use your region (Mumbai example)

TO_EMAIL = "ssoham2002@gmail.com"       # your email (where you'll receive messages)
FROM_EMAIL = "ssoham2002@gmail.com"     # must be verified in SES (can be same as TO)

def lambda_handler(event, context):
    try:
        body = json.loads(event['body'])
        name = body.get('name')
        email = body.get('email')
        message = body.get('message')

        subject = f"New Contact Form Submission from {name}"
        content = f"You received a new message from {name} ({email}):\n\n{message}"

        ses.send_email(
            Source=FROM_EMAIL,
            Destination={'ToAddresses': [TO_EMAIL]},
            Message={
                'Subject': {'Data': subject},
                'Body': {'Text': {'Data': content}}
            }
        )

        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type'
            },
            'body': json.dumps({'message': 'Email sent successfully!'})
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }

