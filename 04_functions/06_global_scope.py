chai_type = "Plain"


def front_Desk():
    def kitchen():
        global chai_type
        chai_type = "Irani"
    kitchen()
    print(f"Chai Type: {chai_type}")
    
    
front_Desk()