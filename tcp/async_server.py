import socket
import select
server=socket.socket()
server.bind(("127.0.0.1",9000))
server.listen()
server.setblocking(False)
sockets=[server]
print("async server listening")
while True:
    readable,_,_=select.select(sockets,[],[])

    for s in readable:
        if s is server:
            conn,addr=server.accept()
            conn.setblocking(False)
            sockets.append(conn)
            print("new client",addr)
        else:
            data=s.recv(1024)
            if not data:
                sockets.remove(s)
                s.close()
                print("client closed")
            else:
                s.send(b"OK")        