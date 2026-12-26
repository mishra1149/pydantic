from pydantic import BaseModel
from typing import List,Dict,optional
class Patient(BaseModel):
    name:str
    age:int
    weight:float
    married:bool|None #required field,may be none but u'll have to pass it 
    # married:bool=False not req to pass by default value is False
    allergies:List[str]|None=None #optional
    # allergy is the list but the elements of the list are strings that is why we used list[str] instead of list[int] or list[float]    
    contacts:Dict[str,str]
    # contacts is the dictionary but the keys and values of the dictionary are strings that is why we used Dict[str,str] instead of Dict[int,int] or Dict[float,float]    
def insert_patient_data(data:Patient):
    print(data.name)
    print(data.age)
    print(data.weight)
    print(data.married)
    print(data.allergies)
    print(data.contacts)
    print('insert into the database')
patient_info={'name':'vishnu','age':30,'weight':60.5,'married':True,'allergies':['dust','pollen'],'contacts':{'email':'vishnu@example.com'  }}  
patient_1=Patient(**patient_info)      
insert_patient_data(patient_1)  
    