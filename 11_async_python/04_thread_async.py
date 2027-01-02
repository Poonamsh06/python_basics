from concurrent.futures import ThreadPoolExecutor
import time
import asyncio


def make_chai(item):
    print(f"Chai type : {item}")
    time.sleep(3)
    return item


async def  main():
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor() as pool:
        result= await loop.run_in_executor(pool, make_chai,"Ginger Chai")
        print(f"Result :- {result}")
        
        
asyncio.run(main())