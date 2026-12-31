def order(flavor):
    try:
        if flavor == "unknown":
            raise ValueError("This flavor doesnot exit")
    except ValueError as e:
        print(f"This value doesnot exist {e}")
    
    else:
        print(f"{flavor} chai is ready")
    finally:
        print(f"Next customer please!!")
           
        
order("unknown")
order("Elachi")