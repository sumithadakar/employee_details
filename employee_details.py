def employee details(name, emp id,department, salary):
    result = (
        f"employee name: {name}\n"
        f"employee id: {emp_id}\n"
        f"department: {department}\n"
        f"salary: {salary}"
    )
    return result
if__name__=="__main__":
    name = "alice"
    emp_id = "E1001"
    department = "it"
    salary = 55000
    print(employee_details(name, emp_id, department, salary))
    
