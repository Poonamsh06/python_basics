# Tea Stall offers for a different prices on differend cup sizes.Write a program that calculate the price of cup size.
# take user input small, medium and large
# Task small = 10, medium =15, large = 20 
#if invalid show "Unavaile Cup size"

#size = input("Enter cup size:").lower
#if size == "small" or size == "medium" or size == "large":
 #   print(f"We will serve your tea shortly")
#else:
#     print("Unavailable Cup size")


size = input("Choose cup size small/medium/large:").lower()
if size == 'small':
    print("Small size is 10 rs")
elif size == 'medium':
    print("Medium size is 15 rs")
elif size == 'large':
    print("large size is 20 rs")
else:
    print("Cup Unavailabe")