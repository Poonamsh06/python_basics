names = [ "Poonam","Radha","Kuldeep","Paras","Navjot"]
bills = [ 100, 200, 1000, 500, 100]

for name,bill in zip(names, bills):
    print(f"Order for : {name} ammount : {bill}")