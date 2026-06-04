import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('EmployeeManagement')

# table.update_item changes specific attributes of an existing record
# Key: identifies WHICH record to update (use the partition key)
# UpdateExpression: defines WHAT to change — 'SET' means assign a new value
# ExpressionAttributeValues: the actual new values (use placeholders like :val)
# ReturnValues='UPDATED_NEW': return the updated attributes so we can print them

response = table.update_item(
    Key={'employee_id': 'EMP001'},
    UpdateExpression='SET salary = :new_salary, designation = :new_designation',
    ExpressionAttributeValues={
        ':new_salary': 85000,
        ':new_designation': 'Senior Software Engineer'
    },
    ReturnValues='UPDATED_NEW'
)

print('Record updated successfully!')
print('Updated attributes:', response['Attributes'])
