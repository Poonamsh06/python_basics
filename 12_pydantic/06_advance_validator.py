from pydantic import BaseModel, model_validator,field_validator
from datetime import datetime


class UserName(BaseModel):
    first_name : str
    last_name : str
    
    @field_validator('first_name','last_name')
    def name_must_be_captilized(cls,v):
        if not  v.istitle():
            raise ValueError("First and last name should be captilized")
        return v
    
    
class UserEmail(BaseModel):
    email : str
    
    @field_validator('email')
    def normalize_email(cls,v):
        return v.lower().strip()
    
    
class Price(BaseModel):
    price : float
    
    @field_validator('price',mode ='before')
    def covert_price(cls,v):
        if isinstance(v,str):
            return float(v.replace('$','').strip())
        
name = UserName(first_name =  'Poonam', last_name= 'Sharma' )

print(name)

price = Price(price="$100")
print(price)