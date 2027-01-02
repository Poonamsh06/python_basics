from pydantic import BaseModel


class Address(BaseModel):
    appartment_num :  int
    street      : str
    city :str
    
class User(BaseModel):
    user_id : int
    name:  str
    address : Address
    
user = {
    'user_id': 101,
    'name': "Poonam",
    'address':{
        'appartment_num': 24,
        'street' : 'ABC',
        'city' : 'Malout'
    }
}


user_data = User(**user)
print(user_data)