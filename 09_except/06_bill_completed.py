class InvalidChaiException(Exception): pass

def chai_order(item, cup):
    menu = {"masala":20,"ginger": 30,"elachi" : 40}
    try:
        if item not in menu:
            raise InvalidChaiException("This falvour not avilable")
        if not isinstance(cup,int):
            raise TypeError("Cups should be in numbers")
        total = menu[item] * cup
        print(f"Total price of {cup} cups and {item} flavor is rs. {total}")
        
    except Exception as e:
        print(e)    
    finally:
        print("Please visit again.....")
        
        
chai_order("mint",3)
chai_order("masala",3)

chai_order("masala","two")

    