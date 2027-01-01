import threading
import time


def take_order():
    for i in range(1,4):
        print(f"take order: {i}")
        time.sleep(2)
        
def brew_chai():
    for i in range(1,4):
        print(f"Breaw chai :{i}")
        time.sleep(3)
#create threads        
take_order_chai=threading.Thread(target= take_order)
brewing = threading.Thread(target=brew_chai)
#start thread
take_order_chai.start()
brewing.start()
#Main thread waits for both workers.
take_order_chai.join()
brewing.join()
print("take order and breawing")

