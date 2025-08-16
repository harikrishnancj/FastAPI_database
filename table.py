from sqlalchemy import Column, Integer, String   
from database import Base                        

# ORM model representing the "Employees" table in the database
class Employee(Base):
    __tablename__ = 'Employees'   # Name of the table in the database
    id = Column(Integer, primary_key=True, index=True)  
    name = Column(String, index=True)  
    email = Column(String, unique=True) 