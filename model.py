from pydantic import BaseModel,Field,EmailStr,field_validator
from datetime import date,datetime
from typing import Annotated,Optional,List,Dict

class Event(BaseModel):
    id:int=Field(min=1,max=1000)
    title:Annotated[str,Field(min_length=5,max_length=30)]
    edate:date
    organizer:Annotated[str,Field(max_length=15)]
    city:str=Field(max_length=5)
    email:EmailStr
    @field_validator('title')
    @classmethod
    def makepasscal(cls,value:str)->str:
        return value.title() #make passcal
    
    @field_validator('edate')
    @classmethod
    def checkdate(cls,v:date)->date:
        today=datetime.now().date()
        if v<today:
            raise ValueError("date should be in present")
        return v
