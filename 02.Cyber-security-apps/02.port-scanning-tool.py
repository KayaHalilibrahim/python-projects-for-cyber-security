import socket



ip = '172.16.118.129'

port = 81

for port in range(1,65535):
    try:
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        s.connect((ip,port))
        print(str(port)," open")
    except Exception as e:
        #print("port",str(port),"closed")
        pass
    finally:
        s.close()


