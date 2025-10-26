import socket
import subprocess

host = '127.0.0.1'
port = 50001

server_scoket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

server_scoket.bind((host,port))  # It connects a specific IP and port to the server.
server_scoket.listen()

conn,addr = server_scoket.accept()
print(f"Connected from: {str(addr)}")  # addr = port and ip adres info to

while True:
    data = conn.recv(1024).decode()
    print(data)

    result = subprocess.run(data,stdout = subprocess.PIPE ,shell=True)
    if(result.stdout.decode()!=""):
       response_data = result.stdout
    else:
        response_data = ("Command Executed").encode
    conn.send(response_data)
conn.close()
