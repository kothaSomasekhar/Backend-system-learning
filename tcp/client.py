import socket
import time
s=socket.socket()
s.connect(("127.0.0.1",9000))


print("connencted sleeping")
time.sleep(9999)