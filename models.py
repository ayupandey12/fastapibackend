#make db tables
from db import Base
from sqlalchemy import Column,Integer,Float,String,Date


class Employeedb(Base):
    __tablename__='employees'
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    age=Column(Integer,nullable=False)
    department=Column(String,nullable=False)
    salary=Column(Float,nullable=False)
    join_date=Column(Date,nullable=False)