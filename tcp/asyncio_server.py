import asyncio
async def handle_client(reader,writer):
    addr=writer.get_extra_info("peername")
    print("client connected:",addr)

    data= await reader.read(1024)
    print("received:",data)

    writer.write(b"ok")
    await writer.drain()

    writer.close()
    await writer.wait_closed()
    print("closed:",addr)

async def main():
    server= await asyncio.start_server(
        handle_client,
        "127.0.0.1",
        9000

    )    
    async with server:
        await server.serve_forever()

asyncio.run(main())