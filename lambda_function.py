import json
import boto3

table = boto3.resource('dynamodb').Table('visitor-count')

def lambda_handler(event, context):
    result = table.update_item(
        Key={'id': 'home'},
        UpdateExpression='ADD visits :one',
        ExpressionAttributeValues={':one': 1},
        ReturnValues='UPDATED_NEW'
    )
    count = int(result['Attributes']['visits'])
    return {
        'statusCode': 200,
        'headers': {'Access-Control-Allow-Origin': '*'},
        'body': json.dumps({'visits': count})
    }
