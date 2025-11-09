import boto3

# DynamoDB resource setup
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')

# Table name exactly as in AWS
table = dynamodb.Table('VisitorCount')

def lambda_handler(event, context):
    try:
        # Use 'id' instead of 'visitorId'
        response = table.get_item(Key={'id': '001'})
        
        if 'Item' in response:
            count = response['Item']['count'] + 1
        else:
            count = 1

        # Update or create the record
        table.put_item(Item={'id': '001', 'count': count})

        return {
            'statusCode': 200,
            'body': f'Visitor Count: {count}'
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': f'Error: {str(e)}'
        }

