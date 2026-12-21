
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


# ==========================================
# FastAPI Application
# ==========================================

app = FastAPI(
    title="Employee Management API",
    description="An API to manage company employees.",
    version="1.0.0",
)


# ==========================================
# Temporary Storage
# ==========================================

employees = []


# ==========================================
# Employee Schema
# ==========================================

class Employee(BaseModel):
    name: str
    email: str
    department: str = "General"
    salary: float = 0


# ==========================================
# CREATE
# ==========================================

@app.post("/employees", status_code=201)
def create_employee(employee: Employee):

    new_employee = {
        "id": len(employees) + 1,
        **employee.model_dump(),
    }

    employees.append(new_employee)

    return new_employee


# ==========================================
# READ - All Employees
# ==========================================

@app.get("/employees")
def get_employees():

    return {
        "count": len(employees),
        "employees": employees,
    }


# ==========================================
# READ - Single Employee
# ==========================================

@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found",
    )


# ==========================================
# UPDATE
# ==========================================

@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employee):

    for existing_employee in employees:

        if existing_employee["id"] == employee_id:

            existing_employee.update(
                employee.model_dump()
            )

            return existing_employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found",
    )


# ==========================================
# DELETE
# ==========================================

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    for employee in employees:

        if employee["id"] == employee_id:

            employees.remove(employee)

            return {
                "message": "Employee deleted successfully",
                "employee_id": employee_id,
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found",
    )


# ==========================================
# HOME
# ==========================================

@app.get("/")
def home():

    return {
        "message": "Welcome to Employee Management API",
        "docs": "/docs",
    }
