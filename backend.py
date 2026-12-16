from fastapi import FastAPI,Depends
from schema import Employeecreate,Employeereplace,EmployeeResponse,Employeeupdate
from models import Employeedb
from db import get_db,Base,engine
from contextlib import asynccontextmanager
from sqlalchemy.orm import Session
from fastapi.exceptions import HTTPException


@asynccontextmanager
async def lifespan(app:FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app=FastAPI(lifespan=lifespan)

@app.get('/')
def home():
    return {"mess":"welcome man!"}

#post endpoint to create employee
@app.post('/addemployee',response_model=EmployeeResponse,status_code=201)
def createemployee(employee:Employeecreate,db:Session=Depends(get_db)):
    isexist=db.get(Employeedb,employee.id)
    if isexist is not None:
        raise HTTPException(status_code=409,detail='employee already exists')
    new_emp=Employeedb(**employee.model_dump())
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp


#get all employees

@app.get('/employees',response_model=list[EmployeeResponse],status_code=201)
def getallemployees(db:Session=Depends(get_db)):
    employees=db.query(Employeedb).all()
    return employees

#get employee by id 