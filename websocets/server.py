import asyncio
import websockets


async def hello(websocket, path):
   # async for message in websocket:
        name = await websocket.recv()
        print(f"<{name}")
        #name = input("Ваше имя")
        greeting = f"Привет{name}!"
        await websocket.send(greeting)
        print(f">{greeting}")


# start_server = websockets.serve(echo, "localhost", 80)
start_server = websockets.serve(hello, "localhost", 80)
asyncio.get_event_loop().run_until_complete(start_server)
asyncio.get_event_loop().run_forever()
#
# async def Hello ():
#     async with websockets.connect("ws://localhost:80") as websocket:
#         name=input("Ваше имя")
#         await websocket.send(name)
#         print(f">{name}")
#         greeting=await websocket.recv()
#         print(f"<{greeting}")
# asyncio.get_event_loop().run_until_complete(Hello())
#         await websocket.send(message)
# #
# #start_server = websockets.serve(echo, "localhost", 80)
# start_server = websockets.serve(echo, "localhost", 80)
# asyncio.get_event_loop().run_until_complete(start_server)
# asyncio.get_event_loop().run_forever()
