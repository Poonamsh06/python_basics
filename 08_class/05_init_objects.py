class Chai:
    def __init__(self,type_,size):
        self.type = type_
        self.size = size
    def summery(self):
        return f"{self.type} order of {self.size} is ready"
        
order = Chai("Masala",120)
print(order.summery())