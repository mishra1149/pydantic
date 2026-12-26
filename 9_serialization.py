from pydantic import BaseModel
class address(BaseModel):
    city:str
    state:str
    pincode:int
class patient(BaseModel):
    name:str
    age:int
    gender:str
    Address:address
      
address_info={'city':'faridabad','state':'haryana','pincode':12345}
address1=address(**address_info)
patient_info={'name':'vishnu','age':30,'gender':'male','Address':address1}
patient_1=patient(**patient_info)
# print(patient_1)
# print(patient_1.Address.city)
# print(patient_1.Address.pincode)
# print(patient_1.name)
data=patient_1.model_dump()
print(data) 
print(type(data))
data1=patient_1.model_dump_json()
print(data1)
print(type(data1))