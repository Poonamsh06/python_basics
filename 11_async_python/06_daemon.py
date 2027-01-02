import time
import threading


def monitoring_tea_temp():
    while True:
        print("Monitor chai temp")
        time.sleep(2)
        
t=threading.Thread(target=monitoring_tea_temp,daemon=True)
t.start()

print("task done ")