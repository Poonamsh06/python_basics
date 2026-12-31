menu = {"Ginger": 30,"Elachi": 20}

try:
    menu["Cardemom"]
except KeyError as e:
    print(f"This key doesnot exist {e}")