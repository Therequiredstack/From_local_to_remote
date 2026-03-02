import asyncio
import os
import psutil

async def coro_a():
   await coro_b()
   print("Simple Coroutine from A")

async def coro_b():
   await coro_c()
   print("Simple Coroutine from B")

async def coro_c():
   print("Simple Coroutine from C")   

async def coro_d():
   print("Simple Coroutine from D")   


A = coro_a()
D = coro_d()



async def d():    
   task_a = asyncio.create_task(A)
   task_d = asyncio.create_task(D)
   await task_a
  

asyncio.run(d())

print(os.getpid())
p = psutil.Process(os.getpid())
print(type(p.threads()[0]))