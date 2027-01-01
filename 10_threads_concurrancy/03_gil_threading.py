import threading
import time

def brew_chai():
    print(f"Start brewing {threading.current_thread().name} .....")
    count=0
    for _ in range(1_00_00_00_00):
        count+=1
    print(f"Start brewing {threading.current_thread().name} .....")  
    
thred1 = threading.Thread(target= brew_chai , name="Barista") 
thred2 = threading.Thread(target= brew_chai , name="Barista11") 


thred1.start()
thred2.start()

start = time.time()
thred1.join()
thred2.join()
end = time.time()

print(f"final time for threading is { end - start:.2f}")

    