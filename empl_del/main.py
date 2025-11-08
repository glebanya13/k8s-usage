import logging
import json
import os
from fastapi import FastAPI, HTTPException, Response
from starlette.middleware.cors import CORSMiddleware

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
logger.addHandler(handler)

app = FastAPI(title="Employee Delete Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FILE = os.getenv("DATA_FILE", "/data/employees.json")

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
    return {"service": "empl_del", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.delete("/employees/{employee_id}")
async def delete_employee(employee_id: int):
    logger.info(f"Deleting employee with ID: {employee_id}")
    
    employees = load_employees()
    employee_to_delete = next((emp for emp in employees if emp.get("id") == employee_id), None)
    
    if not employee_to_delete:
        raise HTTPException(status_code=404, detail=f"Employee with ID {employee_id} not found")
    
    employees = [emp for emp in employees if emp.get("id") != employee_id]
    save_employees(employees)
    
    logger.info(f"Employee {employee_id} ({employee_to_delete.get('name')}) deleted successfully")
    return Response(
        content=json.dumps({
            "message": "Employee deleted successfully",
            "deleted_employee": employee_to_delete
        }, ensure_ascii=False),
        media_type="application/json",
        headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "*",
            "Access-Control-Allow-Headers": "*",
        }
    )

