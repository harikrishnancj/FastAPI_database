from sqlalchemy.orm import Session  
import schemas  
import table  

def get_Employees(db: Session):
    """
    Fetch all employees from the database.

    Parameters:
    - db (Session): SQLAlchemy session object used to interact with the database.

    Returns:
    - List of Employee objects.
    """
    # Query the Employee table and return all records
    return db.query(table.Employee).all()



def get_Employee(db: Session, emp_id: int):
    """
    Fetch a single employee by ID.

    Parameters:
    - db (Session): SQLAlchemy session object.
    - emp_id (int): ID of the employee to fetch.

    Returns:
    - Employee object if found, else None.
    """
    return db.query(table.Employee).filter(table.Employee.id == emp_id).first()



def create_Employee(db: Session, employee: schemas.EmployeeCreate):
    """
    Create a new employee in the database.

    Parameters:
    - db (Session): SQLAlchemy session object.
    - employee (EmployeeCreate): Pydantic schema with employee data.

    Returns:
    - The newly created Employee object.
    """
    # Create a new Employee instance from the table model
    db_employee = table.Employee(
        name=employee.name,
        email=employee.email  
    )
    
    db.add(db_employee)      # Add the new employee to the session
    db.commit()              # Commit the transaction to save in the database
    db.refresh(db_employee)  # Refresh the instance to get updated fields like auto-generated ID
    return db_employee       # Return the newly created employee


def update_Employee(db: Session, emp_id: int, employee: schemas.EmployeeUpdate):
    """
    Update an existing employee's data.

    Parameters:
    - db (Session): SQLAlchemy session object.
    - emp_id (int): ID of the employee to update.
    - employee (EmployeeUpdate): Pydantic schema with updated data.

    Returns:
    - Updated Employee object if found, else None.
    """
    db_employee = db.query(table.Employee).filter(table.Employee.id == emp_id).first()
    
    if db_employee:
        db_employee.name = employee.name
        db_employee.email = employee.email  
        
        db.commit()          
        db.refresh(db_employee)  
    
    return db_employee



def delete_employee(db: Session, emp_id: int):
    """
    Delete an employee from the database.

    Parameters:
    - db (Session): SQLAlchemy session object.
    - emp_id (int): ID of the employee to delete.

    Returns:
    - Deleted Employee object if found, else None.
    """
    db_employee = db.query(table.Employee).filter(table.Employee.id == emp_id).first()
    
    if db_employee:
        db.delete(db_employee)  
        db.commit()            
    
    return db_employee
