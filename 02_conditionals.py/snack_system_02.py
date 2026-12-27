# Take Customer input 
# If Sanck available then take order 
# othervise show unavailability

snack = input("Enter your snack: ").lower()
if snack == "samosa" or  snack == "cookies":
    print(f"Great Choice! We will serve chai and",snack)
else:
    print("Sorry , We onlu serve cookies and samosa with Chai")
