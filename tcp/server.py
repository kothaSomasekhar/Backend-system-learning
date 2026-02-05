import socket
import threading

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("127.0.0.1", 9000))
server_socket.listen()
print("Server is listening on port 9000")
def handle_client(conn,addr):
    print("handling client",addr)
    data=conn.recv(1024)
    print("data received",data)
    conn.send(b"ok")
    print("response sent")
    conn.close()
    print("connection closed")
while True:
    conn,addr=server_socket.accept()
    print("accepted",addr)
    print("active threads:",threading.active_count())
    
    thread=threading.Thread(target=handle_client,args=(conn,addr))
    thread.start()





