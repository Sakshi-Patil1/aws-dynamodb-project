import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('EmployeeManagement')

employees = [
    {'employee_id': 'EMP001', 'first_name': 'Priya', 'last_name': 'Sharma',
     'email': 'priya@tc.com', 'phone': '9876543210', 'department': 'Engineering',
     'designation': 'Software Engineer', 'date_of_joining': '2022-06-15',
     'salary': 75000, 'city': 'Pune', 'gender': 'Female',
     'experience_years': 3, 'is_active': 'YES', 'manager_id': 'EMP005',
     'profile_photo_key': 'photos/EMP001.jpg'},

    {'employee_id': 'EMP002', 'first_name': 'Rahul', 'last_name': 'Verma',
     'email': 'rahul@tc.com', 'phone': '9876543211', 'department': 'Engineering',
     'designation': 'Senior Engineer', 'date_of_joining': '2020-03-10',
     'salary': 110000, 'city': 'Bangalore', 'gender': 'Male',
     'experience_years': 6, 'is_active': 'YES', 'manager_id': 'EMP005',
     'profile_photo_key': 'photos/EMP002.jpg'},

    {'employee_id': 'EMP003', 'first_name': 'Sneha', 'last_name': 'Patil',
     'email': 'sneha@tc.com', 'phone': '9876543212', 'department': 'HR',
     'designation': 'HR Manager', 'date_of_joining': '2019-01-20',
     'salary': 95000, 'city': 'Mumbai', 'gender': 'Female',
     'experience_years': 7, 'is_active': 'YES', 'manager_id': 'EMP009',
     'profile_photo_key': 'photos/EMP003.jpg'},

    {'employee_id': 'EMP004', 'first_name': 'Amit', 'last_name': 'Kumar',
     'email': 'amit@tc.com', 'phone': '9876543213', 'department': 'Finance',
     'designation': 'Accountant', 'date_of_joining': '2021-08-05',
     'salary': 70000, 'city': 'Delhi', 'gender': 'Male',
     'experience_years': 4, 'is_active': 'YES', 'manager_id': 'EMP009',
     'profile_photo_key': 'photos/EMP004.jpg'},

    {'employee_id': 'EMP005', 'first_name': 'Kavitha', 'last_name': 'Nair',
     'email': 'kavitha@tc.com', 'phone': '9876543214', 'department': 'Engineering',
     'designation': 'Tech Lead', 'date_of_joining': '2018-11-30',
     'salary': 140000, 'city': 'Hyderabad', 'gender': 'Female',
     'experience_years': 9, 'is_active': 'YES', 'manager_id': 'EMP018',
     'profile_photo_key': 'photos/EMP005.jpg'},

    {'employee_id': 'EMP006', 'first_name': 'Rohan', 'last_name': 'Mehta',
     'email': 'rohan@tc.com', 'phone': '9876543215', 'department': 'Sales',
     'designation': 'Sales Executive', 'date_of_joining': '2023-02-14',
     'salary': 55000, 'city': 'Pune', 'gender': 'Male',
     'experience_years': 2, 'is_active': 'YES', 'manager_id': 'EMP012',
     'profile_photo_key': 'photos/EMP006.jpg'},

    {'employee_id': 'EMP007', 'first_name': 'Anjali', 'last_name': 'Singh',
     'email': 'anjali@tc.com', 'phone': '9876543216', 'department': 'Marketing',
     'designation': 'Marketing Manager', 'date_of_joining': '2020-07-22',
     'salary': 90000, 'city': 'Mumbai', 'gender': 'Female',
     'experience_years': 6, 'is_active': 'YES', 'manager_id': 'EMP018',
     'profile_photo_key': 'photos/EMP007.jpg'},

    {'employee_id': 'EMP008', 'first_name': 'Vikram', 'last_name': 'Joshi',
     'email': 'vikram@tc.com', 'phone': '9876543217', 'department': 'Engineering',
     'designation': 'DevOps Engineer', 'date_of_joining': '2021-04-18',
     'salary': 105000, 'city': 'Bangalore', 'gender': 'Male',
     'experience_years': 5, 'is_active': 'YES', 'manager_id': 'EMP005',
     'profile_photo_key': 'photos/EMP008.jpg'},

    {'employee_id': 'EMP009', 'first_name': 'Divya', 'last_name': 'Reddy',
     'email': 'divya@tc.com', 'phone': '9876543218', 'department': 'Finance',
     'designation': 'Finance Head', 'date_of_joining': '2017-09-03',
     'salary': 160000, 'city': 'Hyderabad', 'gender': 'Female',
     'experience_years': 10, 'is_active': 'YES', 'manager_id': 'EMP018',
     'profile_photo_key': 'photos/EMP009.jpg'},

    {'employee_id': 'EMP010', 'first_name': 'Suresh', 'last_name': 'Pillai',
     'email': 'suresh@tc.com', 'phone': '9876543219', 'department': 'HR',
     'designation': 'HR Executive', 'date_of_joining': '2022-12-01',
     'salary': 62000, 'city': 'Chennai', 'gender': 'Male',
     'experience_years': 2, 'is_active': 'YES', 'manager_id': 'EMP003',
     'profile_photo_key': 'photos/EMP010.jpg'},

    {'employee_id': 'EMP011', 'first_name': 'Meera', 'last_name': 'Iyer',
     'email': 'meera@tc.com', 'phone': '9876543220', 'department': 'Engineering',
     'designation': 'Junior Developer', 'date_of_joining': '2024-01-15',
     'salary': 48000, 'city': 'Pune', 'gender': 'Female',
     'experience_years': 1, 'is_active': 'YES', 'manager_id': 'EMP005',
     'profile_photo_key': 'photos/EMP011.jpg'},

    {'employee_id': 'EMP012', 'first_name': 'Arjun', 'last_name': 'Desai',
     'email': 'arjun@tc.com', 'phone': '9876543221', 'department': 'Sales',
     'designation': 'Sales Manager', 'date_of_joining': '2019-05-10',
     'salary': 120000, 'city': 'Ahmedabad', 'gender': 'Male',
     'experience_years': 8, 'is_active': 'YES', 'manager_id': 'EMP018',
     'profile_photo_key': 'photos/EMP012.jpg'},

    {'employee_id': 'EMP013', 'first_name': 'Lakshmi', 'last_name': 'Bose',
     'email': 'lakshmi@tc.com', 'phone': '9876543222', 'department': 'Marketing',
     'designation': 'Content Writer', 'date_of_joining': '2023-08-20',
     'salary': 52000, 'city': 'Kolkata', 'gender': 'Female',
     'experience_years': 2, 'is_active': 'YES', 'manager_id': 'EMP007',
     'profile_photo_key': 'photos/EMP013.jpg'},

    {'employee_id': 'EMP014', 'first_name': 'Nikhil', 'last_name': 'Tiwari',
     'email': 'nikhil@tc.com', 'phone': '9876543223', 'department': 'Engineering',
     'designation': 'QA Engineer', 'date_of_joining': '2022-03-30',
     'salary': 68000, 'city': 'Pune', 'gender': 'Male',
     'experience_years': 3, 'is_active': 'YES', 'manager_id': 'EMP005',
     'profile_photo_key': 'photos/EMP014.jpg'},

    {'employee_id': 'EMP015', 'first_name': 'Priyanka', 'last_name': 'Rao',
     'email': 'priyanka@tc.com', 'phone': '9876543224', 'department': 'HR',
     'designation': 'Recruiter', 'date_of_joining': '2021-10-07',
     'salary': 58000, 'city': 'Bangalore', 'gender': 'Female',
     'experience_years': 4, 'is_active': 'YES', 'manager_id': 'EMP003',
     'profile_photo_key': 'photos/EMP015.jpg'},

    {'employee_id': 'EMP016', 'first_name': 'Sanjay', 'last_name': 'Gupta',
     'email': 'sanjay@tc.com', 'phone': '9876543225', 'department': 'Finance',
     'designation': 'CA', 'date_of_joining': '2020-06-25',
     'salary': 88000, 'city': 'Delhi', 'gender': 'Male',
     'experience_years': 6, 'is_active': 'YES', 'manager_id': 'EMP009',
     'profile_photo_key': 'photos/EMP016.jpg'},

    {'employee_id': 'EMP017', 'first_name': 'Pooja', 'last_name': 'Mishra',
     'email': 'pooja@tc.com', 'phone': '9876543226', 'department': 'Marketing',
     'designation': 'Brand Manager', 'date_of_joining': '2018-02-14',
     'salary': 115000, 'city': 'Mumbai', 'gender': 'Female',
     'experience_years': 8, 'is_active': 'NO', 'manager_id': 'EMP018',
     'profile_photo_key': 'photos/EMP017.jpg'},

    {'employee_id': 'EMP018', 'first_name': 'Ravi', 'last_name': 'Khanna',
     'email': 'ravi@tc.com', 'phone': '9876543227', 'department': 'Engineering',
     'designation': 'Architect', 'date_of_joining': '2016-09-01',
     'salary': 180000, 'city': 'Bangalore', 'gender': 'Male',
     'experience_years': 12, 'is_active': 'YES', 'manager_id': 'EMP018',
     'profile_photo_key': 'photos/EMP018.jpg'},

    {'employee_id': 'EMP019', 'first_name': 'Sunita', 'last_name': 'Garg',
     'email': 'sunita@tc.com', 'phone': '9876543228', 'department': 'Sales',
     'designation': 'BDM', 'date_of_joining': '2023-11-10',
     'salary': 65000, 'city': 'Delhi', 'gender': 'Female',
     'experience_years': 3, 'is_active': 'YES', 'manager_id': 'EMP012',
     'profile_photo_key': 'photos/EMP019.jpg'},

    {'employee_id': 'EMP020', 'first_name': 'Kartik', 'last_name': 'Shah',
     'email': 'kartik@tc.com', 'phone': '9876543229', 'department': 'Engineering',
     'designation': 'Intern', 'date_of_joining': '2024-06-01',
     'salary': 25000, 'city': 'Pune', 'gender': 'Male',
     'experience_years': 0, 'is_active': 'YES', 'manager_id': 'EMP005',
     'profile_photo_key': 'photos/EMP020.jpg'},
]

for employee in employees:
    table.put_item(Item=employee)
    print(f'Inserted: {employee["employee_id"]} - {employee["first_name"]} {employee["last_name"]}')

print('All employees inserted successfully!')