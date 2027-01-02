from pydantic import BaseModel
from typing import List, Dict, Optional


class Cart(BaseModel):
    id :int
    name: str
    quantities : Dict[str,int]
    item : List[str]


class Blog(BaseModel):
    title: str
    content :str
    image_url :Optional[str]= None
    
cart_data = {
    'id' : 101,
    'name': 'poonam',
    'quantities' : {'Laptop': 1, 'mouse':2},
    'item' : ["Laptop","mouse"]
}


blog_data = {
    'title': "My Life",
    'content' : 'hgdyegwydgwgdbsahdbhjw',
    'image_url' :'jhdhewhdwebgd'
}

cart = Cart(**cart_data)
print(cart)

blog = Blog(**blog_data)
print(blog)