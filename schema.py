from pydantic import BaseModel,Field,field_validator,ConfigDict
from datetime import date
from typing import Optional

#for post schema
class Employeecreate(BaseModel):
    id:int
    name:str=Field(max_length=25,min_length=3)
    age:int=Field(gt=18)
    department:str
    salary:float=Field(gt=0)
    join_daite:date
    @field_validator('name')
    @classmethod
    def checkname(cls,v:str)->str:
        if not v.isalpha():
            raise ValueError('only alphabets are allowed')
        return v.title() #for passcal

#put schema

class Employeereplace(BaseModel):
    name:str=Field(max_length=25,min_length=3)
    age:int=Field(gt=18)
    department:str
    salary:float=Field(gt=0)
    join_daite:date
    @field_validator('name')
    @classmethod
    def checkname(cls,v:str)->str:
        if not v.isalpha():
            raise ValueError('only alphabets are allowed')
        return v.title() #for passcal

#patch schema
class Employeeupdate(BaseModel):
    name:Optional[str]=Field(default=None,max_length=25,min_length=3)
    age:Optional[int]=Field(default=None,gt=18)
    department:Optional[str]=None
    salary:Optional[float]=Field(default=None,gt=0)
    join_daite:Optional[date]=None
    @field_validator('name')
    @classmethod
    def checkname(cls,v:str)->str:
        if not v.isalpha():
            raise ValueError('only alphabets are allowed')
        return v.title() #for passcal

#response schema
class EmployeeResponse(BaseModel):
    id:int
    name:str
    age:int
    department:str
    salary:float
    join_date:date
    model_config=ConfigDict(from_attributes=True)