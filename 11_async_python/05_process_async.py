from concurrent.futures import ProcessPoolExecutor
import time 
import asyncio


def encrypt(data):
    print(f"Encrypt this data :- {data}")
    time.sleep(2)
    return f"Encrypt data :- {data[::-1]}"
    
async def main():
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        result =await loop.run_in_executor(pool,encrypt,"Sharma_123_Poonam")
        print(f'{result}')
        
if __name__ == "__main__":
    asyncio.run(main())