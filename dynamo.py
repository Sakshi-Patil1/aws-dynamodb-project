import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource('dynamodb')

try:
    table = dynamodb.create_table(
        TableName='EmployeeManagement',
        KeySchema=[
            {'AttributeName': 'employee_id', 'KeyType': 'HASH'}
        ],
        AttributeDefinitions=[
            {'AttributeName': 'employee_id', 'AttributeType': 'S'}
        ],
        BillingMode='PAY_PER_REQUEST'
    )
    table.meta.client.get_waiter('table_exists').wait(TableName='EmployeeManagement')
    print('Table created successfully!')

except ClientError as e:
    if e.response['Error']['Code'] == 'ResourceInUseException':
        print('Table already exists — no need to create it again.')
        print('You can proceed to insert_records.py')
    else:
        print('Unexpected error:', e)