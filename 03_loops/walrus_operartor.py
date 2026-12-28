availabe_size =[ "small", "large","medium"]

if(requested_size := input("Enter your cup size: ").lower()) in availabe_size:
    print(f"your {requested_size} cup is ready")
else:
     print("not available")