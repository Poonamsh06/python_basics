from typing import Optional
from pydantic import BaseModel, field_validator, model_validator

class User(BaseModel):
    username : str
    
    @field_validator("username")
    def username_validator(cls,v):
        if len(v)< 4:
            raise ValueError(f"{v} must be 4 characters")
        return v
    
class SignUpData(BaseModel):
    password : str
    confirm_password : str
    
    @model_validator(mode='after')
    def password_match(cls,val):
        if val.password != val.confirm_password:
            raise ValueError("Confirm password should be matched with password")
        return val
        
user = SignUpData(
    password="Poonam123",
    confirm_password="Poonam123"
)

print(user)
