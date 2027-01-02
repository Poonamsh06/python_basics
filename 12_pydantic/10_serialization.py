from pydantic import BaseModel,ConfigDict
from typing import List,Optional
from datetime import datetime

class Address(BaseModel):
    street : str
    city : str
    state : str
    country: str
    postal_code : int
    
    
class User(BaseModel):
    user_id : int 
    name : str
    phone_number : int 
    email : str 
    is_active : bool
    created_at : datetime
    tags: List['str'] = []
    
#model_config = ConfigDict(
#    json_encoders={
 #       datetime: lambda v: v.strftime(%d-%m-%y %H:%M:%S)
 #   }
#)
    
user_data = {
    'user_id' : 100,
    'name': 'Poonam',
    'phone_number': 62846439877,
    'email': 'poonam@gmail.com',
    'is_active' : True,
    'created_at' : 2-1-2027 ,
    'address':{
        'street' : 'ABC',
        'state': 'Punjab',
        'city' : 'Malout',
        'country' : 'India',
        'postal_code': 152107
        
    }
    }    


user  = User(**user_data)  
print(user)
print('=='*30)
user_dict = user.model_dump()
print(user_dict)

print('=='*30)

user_dict1 = user.model_dump_json()
print(user_dict1)