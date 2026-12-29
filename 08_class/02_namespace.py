class Chai:
    origin = "India"
    
print(Chai.origin)

masala = Chai()
masala.is_hot = False
masala.type = "Lemon"

print(f"masala : {masala.origin}")
print(f"masala : {masala.is_hot}")
print(f"masala : {masala.type}")
masala.is_hot = True
print(f"masala : {masala.is_hot}")
