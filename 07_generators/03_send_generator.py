def chai_order():
    print("Preparing the order")
    order = yield 
    while True:
       print(f"Prepared {order}") 
       order = yield
       
       
stall = chai_order()# create the generator
next(stall) # start the generator
stall.send("Masala Chai")
stall.close()



