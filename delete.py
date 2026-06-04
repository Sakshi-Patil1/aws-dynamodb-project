import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('EmployeeManagement')

employee_to_delete = 'EMP020'  # Kartik Shah, the intern

# First, let's confirm the record exists before deleting
check = table.get_item(Key={'employee_id': employee_to_delete})
if 'Item' not in check:
    print(f'{employee_to_delete} does not exist. Nothing to delete.')
else:
    name = check['Item']['first_name'] + ' ' + check['Item']['last_name']
    print(f'Deleting: {employee_to_delete} - {name}')

    # table.delete_item removes the record permanently
    # There is no Recycle Bin — once deleted, it is gone
    table.delete_item(Key={'employee_id': employee_to_delete})
    print('Record deleted successfully!')

    # Verify deletion
    verify = table.get_item(Key={'employee_id': employee_to_delete})
    if 'Item' not in verify:
        print(f'{employee_to_delete} is confirmed deleted from the table.')
