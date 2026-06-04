import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('EmployeeManagement')

# table.get_item fetches exactly ONE item using the partition key
# This is the fastest way to get a record — DynamoDB goes directly to it
response = table.get_item(
    Key={
        'employee_id': 'EMP001'  # the partition key value we want
    }
)

# The response dictionary has a key called 'Item' that contains the record
# We use .get() so that if the employee is not found, we get None instead of an error
employee = response.get('Item')

if employee:
    print('Employee Found!')
    print('Name:       ', employee['first_name'], employee['last_name'])
    print('Department: ', employee['department'])
    print('Salary:     ', employee['salary'])
    print('City:       ', employee['city'])
else:
    print('Employee not found')
