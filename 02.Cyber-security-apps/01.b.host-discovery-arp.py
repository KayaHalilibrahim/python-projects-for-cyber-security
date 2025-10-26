from scapy.all import *

eth = Ether()
arp = ARP()

eth.dst = 'ff:ff:ff:ff:ff:ff' # for mac adres broadcast 

arp.pdst = '172.16.118.0/24'  # destination ip

bcPckt = eth / arp # broadcast package

bcPckt.show()

ans,unans = srp(bcPckt,timeout=5)   # srp = send and receive package. In layer 2 we need to use "p" as a srp.

ans.summary()
print('#'*30)
unans.summary()