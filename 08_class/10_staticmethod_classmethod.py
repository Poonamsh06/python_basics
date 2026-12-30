#ClassMethod
class Chai:
    
    chai_type = "Ginger"
    
    @classmethod
    def order(cls):
        return cls.chai_type
    
print( Chai.order())



#StaticMethod


class Chai_order():
   
    @staticmethod
    def calculate_price(cups, price):
        return cups * price

        
        
        
print(f"{Chai_order.calculate_price(3,20)}")