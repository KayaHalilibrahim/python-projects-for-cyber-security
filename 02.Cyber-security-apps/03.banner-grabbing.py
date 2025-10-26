import socket

ip = '172.16.118.129'

port = 81

for port in range(1,100):
    try:
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        s.settimeout(5.0)
        s.connect((ip,port))
        response = s.recv(1024)
        print(str(port)," open : Banner", response.decode())
    
    except socket.timeout as t:
        if(port==80):
            httpMessage = "GET / HTTP/1.0\r\n\r\n"
            s.send(httpMessage.encode())
            httpRcv = s.recv(1024)
            print(str(port)," open : Banner:", httpRcv.decode())

        else:
            print(str(port)," use different method")
        
    
    except Exception as e:
        #print("port",str(port),"closed : reason: ",str(e))
        pass
    finally:
        s.close()


