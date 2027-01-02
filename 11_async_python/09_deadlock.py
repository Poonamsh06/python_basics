import threading

lock_a = threading.Lock()
lock_b = threading.Lock()

def task1():
    with lock_a:
        print("Task 1 for lock a")
        with lock_b:
            print("task 1 for lock b")
def task2():
    with lock_b:
        print("Task 2 for lock b")
        with lock_a:
            print("task 2 for lock a")
t1 = threading.Thread(target=task1) 
t2 = threading.Thread(target=task2) 

t1.start()
t2.start()

t1.join()
t2.join()                      