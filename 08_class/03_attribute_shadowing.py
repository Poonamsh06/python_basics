class Chai:
    temprature = "Hot"
    chai_type = "Masala"
    
cutting = Chai()
cutting.temprature ="Mild"
cutting.cup = "Small"
print(f"Chai {cutting.temprature}")
print(f"Chai {cutting.chai_type}")
print(f"Chai {cutting.cup}")

del cutting.temprature

del cutting.cup
print(f"Chai {cutting.temprature}")
print(f"Chai {cutting.cup}")