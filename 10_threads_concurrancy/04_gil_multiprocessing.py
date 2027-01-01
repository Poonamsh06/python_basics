from multiprocessing import Process
import time


def count_process():
    count =0
    print(f"Start counting")
    for _ in range(100_00_00_00):
        count +=1
    print("End Counting")
    
if __name__ == "__main__":
    p1 = Process(target=count_process)
    p2 = Process(target=count_process)
    start = time.time() 
    p1.start()
    p2.start()
    
    p1.join()
    p2.join()
    end = time.time()
    print(f"Time : {end-start:.2f}")