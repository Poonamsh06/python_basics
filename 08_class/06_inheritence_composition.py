class Chai:
    
    def __init__(self,type_, size):
        self.type = type_
        self.size= size
        
    def order(self):
        print(f"{self.type} chai and {self.size} cup size")
        
class GingerChai(Chai):
    
    def __init__(self,type_,size,ginger_level):
        super().__init__(type_,size)
        self.ginger_level = ginger_level
    
    def add_Masala(self):
        print("Add Ginger masala")

class ElachiChai(Chai):
    def serving(self):
        print("Add elachi masala")
 
class ChaiMaker:
    def prepare(self,chai):
        print("preparing the chai")
        chai.order()
        
gingerChai= GingerChai("Ginger",120,"small")           
chaiMaker = ChaiMaker()

chaiMaker.prepare(gingerChai)
