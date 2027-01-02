import asyncio

async def brew(name):
    print(f"{name} chai is brewing....")
    await asyncio.sleep(3)
    print(f"{name} chai is ready....")
    
async def main():
    await asyncio.gather(brew("Masala"),brew("ginger"),brew("green"))
    
    
asyncio.run(main())
    