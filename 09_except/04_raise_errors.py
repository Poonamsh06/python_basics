flavors = ["ginger","elachi", "masala"]

def order(flavor):
    
    if flavor not in flavors:
        raise ValueError("unsupported flavor")
    print(f"flavour chai {flavor}")
    
    
order("mint")