import threading

lock = threading.Lock()

balance = 1000

def withdraw(amount):
    global balance

    with lock:
        if balance >= amount:
            balance -= amount
            print(f"Withdrawn: {amount}")
            print(f"Remaining balance: {balance}")
        else:
            print("Insufficient balance")

t1 = threading.Thread(target=withdraw, args=(500,))
t2 = threading.Thread(target=withdraw, args=(700,))

t1.start()
t2.start()

t1.join()
t2.join()