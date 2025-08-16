from pydantic import BaseModel, EmailStr   # BaseModel is for schema validation, EmailStr ensures valid emails
from typing import Optional               


class Employeebase(BaseModel):
    name: str              
    Email: EmailStr        


class EmployeeCreate(Employeebase):
    
    pass 

# Schema for updating employee details
class EmployeeUpdate(Employeebase):
    '''
    name: Optional[str] = None
    Email: Optional[EmailStr] = None
    '''

# Schema for sending data back to the client (response model)
class EmployeeOut(Employeebase):
    id: int   # Database-generated ID (auto-increment)
    class Config:
        # orm_mode=True allows Pydantic to read ORM objects (SQLAlchemy)
        # instead of just dicts → very important in FastAPI
        orm_mode = True
