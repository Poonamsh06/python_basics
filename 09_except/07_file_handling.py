#try:
#    file = open("order.text","w")
#
#    file.write("Two cup masla chai")
#finally:
#    file.close()

#with keyword adds try except automatically

with open("order.text","w") as file:
    file.write("3 cups chai")