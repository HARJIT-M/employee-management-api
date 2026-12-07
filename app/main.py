
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Employee Management API")

# Employee data model
class Employee(BaseModel):
    name: str
    department: str
    salary: float


# Temporary employee storage
employees = []
next_id = 1


# Home endpoint
@app.get("/")
def home():
    return {"message": "Employee Management API is running"}


# Add employee
@app.post("/employees")
def add_employee(employee: Employee):
    global next_id

    new_employee = {
        "id": next_id,
        "name": employee.name,
        "department": employee.department,
        "salary": employee.salary
    }

    employees.append(new_employee)
    next_id += 1

    return new_employee


# Get all employees
@app.get("/employees")
def get_employees():
    return employees


# Get employee by ID
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# Update employee
@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, updated_employee: Employee):

    for employee in employees:
        if employee["id"] == employee_id:

            employee["name"] = updated_employee.name
            employee["department"] = updated_employee.department
            employee["salary"] = updated_employee.salary

            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# Delete employee
@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:

            employees.remove(employee)

            return {"message": "Employee deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
