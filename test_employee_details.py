from employee import employee_details

def test_employee_details():
    expected_output = {
        "Employee ID": "E001",
        "Employee Name": "Alice",
        "Department": "IT",
        "Salary": 50000
    }

    assert employee_details() == expected_output
