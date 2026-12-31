def process_order(item,quantity):
    
    try:
        price = {"masala" :20}[item]
        cost = price *quantity
        print(f"Total cost: {cost}")
    except KeyError:
        print("This value doesnot exit")
    except TypeError:
        print("Quantity should be number.")
        
process_order("ginger",2)
process_order("masala","Two")