import logging
import json
import os
from typing import Optional
from fastapi import FastAPI, HTTPException, Response
from starlette.middleware.cors import CORSMiddleware
from pydantic import BaseModel

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
logger.addHandler(handler)

app = FastAPI(title="Employee Update Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FILE = os.getenv("DATA_FILE", "/data/employees.json")

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    position: Optional[str] = None
    email: Optional[str] = None

def load_employees():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []

def save_employees(employees):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(employees, f, indent=2, ensure_ascii=False)

@app.get("/")
async def root():
    return {"service": "empl_upd", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.put("/employees/{employee_id}")
async def update_employee(employee_id: int, employee_update: EmployeeUpdate):
    logger.info(f"Updating employee with ID: {employee_id}")
    
    employees = load_employees()
    employee_index = next((i for i, emp in enumerate(employees) if emp.get("id") == employee_id), None)
    
    if employee_index is None:
        raise HTTPException(status_code=404, detail=f"Employee with ID {employee_id} not found")
    
    if employee_update.email:
        if any(emp.get("email") == employee_update.email and emp.get("id") != employee_id 
               for emp in employees):
            raise HTTPException(status_code=400, detail="Employee with this email already exists")
    
    employee = employees[employee_index]
    update_data = employee_update.dict(exclude_unset=True)
    
    for key, value in update_data.items():
        if value is not None:
            employee[key] = value
    
    save_employees(employees)
    
    logger.info(f"Employee {employee_id} updated successfully")
    return Response(
        content=json.dumps({
            "message": "Employee updated successfully",
            "employee": employee
        }, ensure_ascii=False),
        media_type="application/json",
        headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "*",
            "Access-Control-Allow-Headers": "*",
        }
    )

