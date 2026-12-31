class OutOfIngrediantsError(Exception):
    pass


def chai(milk,sugar):
    if milk ==0 or sugar== 0:
        raise OutOfIngrediantsError("Milk or sugar not out of stock")
    print("chai is ready")
    
    
chai(1,0)