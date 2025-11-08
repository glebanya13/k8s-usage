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

app = FastAPI(title="Employee Create Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FILE = os.getenv("DATA_FILE", "/data/employees.json")

class Employee(BaseModel):
    id: Optional[int] = None
    name: str
    position: str
    email: str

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
    return {"service": "empl_cre", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/employees", response_model=Employee)
async def create_employee(employee: Employee):
    logger.info(f"Creating employee: {employee.name}")
    
    employees = load_employees()
    
    if any(emp.get("email") == employee.email for emp in employees):
        raise HTTPException(status_code=400, detail="Employee with this email already exists")
    
    new_id = max((emp.get("id", 0) for emp in employees), default=0) + 1
    employee.id = new_id
    employee_dict = employee.dict()
    
    employees.append(employee_dict)
    save_employees(employees)
    
    logger.info(f"Employee created with ID: {new_id}")
    return Response(
        content=json.dumps(employee_dict, ensure_ascii=False),
        media_type="application/json",
        headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "*",
            "Access-Control-Allow-Headers": "*",
        }
    )

