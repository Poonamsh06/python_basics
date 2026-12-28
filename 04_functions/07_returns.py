# nothing return
def chai_order():
    pass

chai_order()


#one value
def cup_count():
    return 10

count = cup_count()
print(count)


# Multiple return
def chai_report():
    return 100,20, 30 ,40 

lemon, ginger, elachi, _ = chai_report()
print(f"{lemon},{ginger},{elachi}")


#return before function
def chai_status(cup_left):
    if cup_left == 0:
        return "Sorry"
    return cup_left

cups = chai_status(0)

print(cups)