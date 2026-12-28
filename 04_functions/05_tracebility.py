def add_vat(price, vat_rate):
    return price * (100+vat_rate)/100


orders =[ 100,500, 120]

for price in orders:
    final_ammount = add_vat(price, 10)
    print(f"Originakl price : {price}, Vat price : {final_ammount}")