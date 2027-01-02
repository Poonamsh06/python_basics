from pydantic import BaseModel
from typing import List,Optional, Union

class Country(BaseModel):
    name : str
    country_code : int 
    
class State(BaseModel):
    name :str
    country : Country
    
class City(BaseModel):
    name :str
    pin_code: int
    state: State
    
class Address(BaseModel):
   street_name: str
   city: City
   state : State
   
class Organization(BaseModel):
    name : str
    address : List[Address] =[]
    head_quarter_address : Address
    
class TextContent(BaseModel):
    type : str ='text'
    content :str
    
class ImageContent(BaseModel):
    type : str = 'Image'
    url : str
    
class Articles(BaseModel):
    name :str 
    sections : List[Union[TextContent,ImageContent]]