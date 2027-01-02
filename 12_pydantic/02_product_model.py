from pydantic import BaseModel


class Product(BaseModel):
    id : int
    name : str
    in_stock : bool = True
    price : float
    
    
product_one = Product(id = 1, name = "laptop", in_stock=True, price = 90000.00)

print(product_one)

   
product_two = Product(id = 2, name = "Mouse", price = 900.00)

print(product_two)