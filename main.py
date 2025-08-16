# -------------------------------
# Import dependencies
# -------------------------------
from fastapi import FastAPI, HTTPException, Depends   # FastAPI tools
from sqlalchemy.orm import Session                    # SQLAlchemy DB session
from database import Engine, SessionLocal, Base       # DB setup (engine, session, base model)
from typing import List                               # For response type hints
import schemas, table, function                       # Your custom modules (schemas, models, crud functions)


# -------------------------------
# Create database tables
# -------------------------------
# This will create all tables defined in "table.py" models, if they don't exist already.
Base.metadata.create_all(bind=Engine)


# -------------------------------
# Initialize FastAPI app
# -------------------------------
app = FastAPI()


# -------------------------------
# Dependency: Provide a DB session for each request
# -------------------------------
def get_db():
    """
    Creates a new database session for each request,
    and closes it after the request is finished.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------------------
# 1. Create an employee
# -------------------------------
@app.post('/employees', response_model=schemas.EmployeeOut)
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    """
    Create a new employee in the database.
    - Takes data from EmployeeCreate schema (name, email).
    - Returns EmployeeOut (includes id).
    """
    return function.create_Employee(db, employee)


# -------------------------------
# 2. Get all employees
# -------------------------------
@app.get('/employees', response_model=List[schemas.EmployeeOut])
def get_employees(db: Session = Depends(get_db)):
    """
    Fetch all employees from the database.
    - Returns a list of EmployeeOut objects.
    """
    return function.get_Employees(db)


# -------------------------------
# 3. Get a specific employee by ID
# -------------------------------
@app.get('/employees/{emp_id}', response_model=schemas.EmployeeOut)
def get_employee(emp_id: int, db: Session = Depends(get_db)):
    """
    Fetch one employee by ID.
    - If employee doesn't exist, raises 404 error.
    """
    employee = function.get_Employee(db, emp_id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


# -------------------------------
# 4. Update an employee
# -------------------------------
@app.put('/employees/{emp_id}', response_model=schemas.EmployeeOut)
def update_emp(emp_id: int, employee: schemas.EmployeeUpdate, db: Session = Depends(get_db)):
    """
    Update an existing employee by ID.
    - Input validated by EmployeeUpdate schema.
    - If not found, raises 404.
    """
    db_employee = function.update_employee(db, emp_id, employee)
    if db_employee is None:
        raise HTTPException(status_code=404, detail='Employee Not Found')
    return db_employee


# -------------------------------
# 5. Delete an employee
# -------------------------------
@app.delete('/employees/{emp_id}', response_model=dict)
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    """
    Delete an employee by ID.
    - If employee not found, raises 404.
    - Otherwise returns a success message.
    """
    employee = function.delete_employee(db, emp_id)
    if employee is None:
        raise HTTPException(status_code=404, detail='Employee Not Found')
    
    return {'detail': 'Employee Deleted'}
