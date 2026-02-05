import asyncio
async def handle_client(reader,writer):
    data=await reader.read(1024)
    request=data.decode()

    print("Raw request:\n",request)

    response=(
        "HTTP/1.1 200 OK\r\n"
        "content-Type: text/plain\r\n"
        "content-length:2\r\n"
        "\r\n"
        "OK"
    )
    writer.write(response.encode())
    await writer.drain()
    writer.close()
    await writer.wait_closed()

async def main():
    server=await asyncio.start_server(
        handle_client,
        "127.0.0.1",
        8000
    )
    async with server:
        await server.serve_forever()
asyncio.run(main())           