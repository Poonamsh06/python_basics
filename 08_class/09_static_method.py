class Chai:
    @staticmethod  #decorators
    def ingrediants(text):
      
        return [item.strip() for item in text]
    
    
    
raw =["Water","Milk","Ginger","Elachi"]

cleaned = Chai.ingrediants(raw)
print(type(raw))
print(f"{cleaned}")