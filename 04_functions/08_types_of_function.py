# pure function
def chai_order(cup):
    return cup*10

print(f"Cup count:{chai_order(5)}")

temp_cup= 10

# impure function- not recomemded
def impure():
    global temp_cup
    return temp_cup*10

print(f"Cup count:{impure()}")

# Recursive
def chai_order(n):
    if n==0:
        return " Order Done"
    return chai_order(n-1)



print(f"Cup count total:{chai_order(3)}")

#lambda function- anonymous function

chai_types =[ "Kadak","Ginger","Kadak","Tulsi"]

#syntax = lambda arguments : expression
strong_chai = list(filter(lambda chai: chai!="Kadak",chai_types))

print(strong_chai)