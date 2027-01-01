import threading
import time

def toast_maker(type_,wait):
    print(f"Type of toast is {type_}")
    time.sleep(wait)
    print(f" {type_} toast is ready ")
start= time.time()
thread1 = threading.Thread(target=toast_maker, args=("Butter toast",2))
thread2 = threading.Thread(target=toast_maker, args=("Butter and garlic toast",3))


thread1.start()
thread2.start()

thread1.join()
thread2.join()

end= time.time()

print(f"Time taken for toast : {end-start:.2f}")