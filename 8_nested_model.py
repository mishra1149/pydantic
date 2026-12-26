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
print(patient_1)
print(patient_1.Address.city)
print(patient_1.Address.pincode)
print(patient_1.name)





# Better organization of related data (e.g., vitals, address, insurance)

# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)

# Readability: Easier for developers and API consumers to understand

# Validation: Nested models are validated automatically—no extra work needed 
