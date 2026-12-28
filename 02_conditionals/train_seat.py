seat_type = input("Enter your seat type: ").lower()

match seat_type:
    case 'sleeper':
        print('Non ac : Beds Avialable')
    case 'ac':
        print('Air Condition : Beds Avialable')
    case 'luxury':
        print('Cabin Reserved')  
    case 'general':
        print('non Reserved saets')  
    case _:
        print('Seats Not Avialable')