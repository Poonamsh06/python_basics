class ChaiCup:
    size = 120 
    
    def describe(self):
        return f"Chai cup size is {self.size}"
        
cup = ChaiCup()
print(cup.describe())
print(ChaiCup.describe(cup))
        