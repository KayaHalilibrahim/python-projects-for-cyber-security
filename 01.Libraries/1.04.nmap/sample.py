import nmap

scanner = nmap.PortScanner()

ip = '172.16.118.129'


scanner.scan(ip,'0-100','-sV')
# print(scanner.scaninfo())    # {'tcp': {'method': 'syn', 'services': '0-100'}}

# print(scanner)    # <nmap.nmap.PortScanner object at 0x7f277ad1e050>  --> nmap objesi olduğunu söyledi

# print(f"{ip} :{scanner[ip].state()}") # Host: 172.16.118.129 :up

# print("Protocols: ",scanner[ip].all_protocols())  # ['tcp']

# print("Open Ports: ",scanner[ip]['tcp'].keys())  #Open Ports:  dict_keys([21, 22, 23, 25, 53, 80])

# print(scanner[ip]['tcp'][21])



for port in scanner[ip]['tcp'].keys():
    # print(scanner[ip]['tcp'][port])
    name = scanner[ip]['tcp'][port]['name']
    service = scanner[ip]['tcp'][port]['product']
    version = scanner[ip]['tcp'][port]['version']

    print(port,name,service,version)


"""
Output:
21 ftp vsftpd 2.3.4
22 ssh OpenSSH 4.7p1 Debian 8ubuntu1
23 telnet Linux telnetd 
25 smtp Postfix smtpd 
53 domain ISC BIND 9.4.2
80 http Apache httpd 2.2.8
"""