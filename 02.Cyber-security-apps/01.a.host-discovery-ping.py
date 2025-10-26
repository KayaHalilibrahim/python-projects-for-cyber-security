from scapy.all import *

ip = IP()
icmp = ICMP()

pingPckt = ip/icmp

addr = "172.16.118."


for i in range(125,135):
    pingPckt[IP].dst=addr+str(i)
    #print(pingPckt[IP].dst) 
    response = sr1(pingPckt,timeout=0.5,verbose=False)
    #print(response)
    if (response):
        print(pingPckt[IP].dst, "is Up.")
    else:
        pass
