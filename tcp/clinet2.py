import socket
s1=socket.socket()
s1.connect(("127.0.0.1",9000))
s1.send(b"hello2")
print(s1.recv(1024))