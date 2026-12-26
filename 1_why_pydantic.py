
from pydantic import BaseModel, Field
from typing import Optional
class patient(BaseModel):
    name:str
    age:int=Field
    weight:float
    married:bool|None=None #optional field, can be None or u can neglect it without pass
def insert_patient_data(data:patient):
    print(data.name)
    print(data.age)
    print(data.weight)
    print(data.married)

    print('insert into the database')   
patient_info={'name':'vishnu','age':30,'weight':60.5}
patient_1=patient(**patient_info)
insert_patient_data(patient_1)    