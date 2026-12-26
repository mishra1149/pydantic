from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import Annotated
class Patient(BaseModel):
    name:str=Annotated[str, Field(..., min_length=3, max_length=50,title='Name', description='Name should be minimum 3 characters and maximum 50 characters'    )]     
    age:int=Annotated[int, Field(..., gt=0, lt=150,description='Age should be greater than 0 and less than 150')]
    weight:Annotated[float, Field(..., gt=0, lt=200,strict=True)] 
    email:EmailStr
    linkedin:AnyUrl
    married:Annotated[bool,Field(default=None,description='is the patient is married or not')]
data=Patient(
    name='vishnu',
    age=20,
    weight=70,
    email='vishnu123@gmail.com',
    linkedin='https://www.linkedin.com/1322',
)    
print(data.model_dump_json(indent=4))

