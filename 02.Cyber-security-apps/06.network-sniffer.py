from scapy.all import *

def sniffPckt(pckt):
    pckt.show()

def start_sniff():
    scapy_sniff = sniff(prn=sniffPckt, timeout=50,iface='wlp2s0',stop_filter = lambda x: x.haslayer('ICMP'))

    wrpcap('06.output_sniff',scapy_sniff)

def start_read():
    scapy_cap = rdpcap('06.output_sniff')
    ip_list =[]

    for  pckt in scapy_cap:
        if pckt[IP].src not in ip_list:
            ip_list.append(pckt[IP].src)
    
    print(ip_list)

print("""
      1: sniff
      2: read
      """)

choice = input (">>")

if (choice=='1'):
    start_sniff()
elif (choice=='2'):
    start_read()
else:
    print("Incorrect input")