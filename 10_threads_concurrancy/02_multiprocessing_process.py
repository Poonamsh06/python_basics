from multiprocessing import Process
import time


def brew_chai(name):
    print(f"{name} chai is brewing .....")
    time.sleep(3)
    print(f"{name} chai brewing end.....")
    
if __name__ == "__main__":
    #create process
    for i in range(3):
        p1 = Process(target= brew_chai, args= (f"Masala {i}",))
        p2 = Process(target= brew_chai, args= (f"Elachi {i}",))
        p3 = Process(target= brew_chai, args= (f"Ginger {i}",))
#sta    rt process
        p1.start()
        p2.start()
        p3.start()   
        #join 
        p1.join()
        p2.join()
        p3.join()  
        print("All chai orders completed!")
    
    