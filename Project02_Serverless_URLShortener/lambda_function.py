import boto3
import json
import string
import random

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('UrlShortener')

def lambda_handler(event, context):
    sts = boto3.client("sts")
    caller_identity = sts.get_caller_identity()
    print("Caller Identity:", json.dumps(caller_identity))  # 👈 this prints the actual IAM role being used

    try:
        if event.get('httpMethod') == 'POST':
            body = json.loads(event['body'])
            long_url = body['longUrl']
            short_id = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
            table.put_item(Item={'shortId': short_id, 'longUrl': long_url})
            return {
                'statusCode': 200,
                'body': json.dumps({'shortId': short_id, 'longUrl': long_url})
            }

        return {
            'statusCode': 400,
            'body': json.dumps({'error': 'Invalid request'})
        }

    except Exception as e:
        print("Error:", str(e))
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }