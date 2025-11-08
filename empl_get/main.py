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

app = FastAPI(title="Employee Get Service")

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

@app.get("/")
async def root():
    return {"service": "empl_get", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.options("/employees")
async def options_employees():
    return {}

@app.get("/employees")
async def list_employees():
    employees = load_employees()
    return Response(
        content=json.dumps({"employees": employees, "count": len(employees)}),
        media_type="application/json",
        headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "*",
            "Access-Control-Allow-Headers": "*",
        }
    )

@app.get("/employees/{employee_id}")
async def get_employee(employee_id: int):
    employees = load_employees()
    
    for emp in employees:
        if emp.get("id") == employee_id:
            return {"employee": emp}
    
    raise HTTPException(status_code=404, detail=f"Employee with ID {employee_id} not found")

