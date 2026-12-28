flavors = ["Gimger", "Tulsi", "Out of stock","Lemon","Discountinued"]

for item in flavors:
    if item == "Out of stock":
       
        continue
    if item == "Discountinued":
        break
    print(f"Flavour name :{item}")
print(f"Out of the loop ")