"""CONNECT-only proxy: the agent container's single way out, limited to the hosts given as arguments."""

import asyncio
import sys

ALLOWED = set(sys.argv[1:])


async def pipe(reader, writer):
    try:
        while data := await reader.read(65536):
            writer.write(data)
            await writer.drain()
    except OSError:
        pass
    finally:
        writer.close()


async def handle(reader, writer):
    try:
        request = (await reader.readuntil(b"\r\n\r\n")).split(b"\r\n")[0].decode("latin-1").split()
        host, _, port = request[1].rpartition(":")
        if request[0] != "CONNECT" or host not in ALLOWED or port != "443":
            print("denied", *request[:2], flush=True)
            writer.write(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n")
            await writer.drain()
            writer.close()
            return
        up_reader, up_writer = await asyncio.open_connection(host, 443)
        writer.write(b"HTTP/1.1 200 Connection established\r\n\r\n")
        await writer.drain()
        await asyncio.gather(pipe(reader, up_writer), pipe(up_reader, writer))
    except (OSError, IndexError, asyncio.IncompleteReadError, asyncio.LimitOverrunError):
        writer.close()


async def main():
    server = await asyncio.start_server(handle, "0.0.0.0", 3128)
    print("ready", flush=True)
    await server.serve_forever()


asyncio.run(main())
