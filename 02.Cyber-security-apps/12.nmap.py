import nmap

nm = nmap.PortScanner()

ip_range ="10.68.96.179/21"

nm.scan(ip_range, arguments='-sn')

# for host in nm.all_hosts():
#            print(host)


ip_list = ' '.join(nm.all_hosts())
print(ip_list)

nm.scan(ip_list,arguments="-sV")

# print(nm.scaninfo())

http_ip_list = []
http_port_list = [],


for ip in nm.all_hosts():
        if "tcp" in nm[ip]:
            print(nm[ip]['tcp'].keys())
            print('---'*20)
            for port in nm[ip]['tcp'].keys():
                  if(nm[ip]['tcp'][port]['name'] == "http"):
                    name = nm[ip]['tcp'][port]['name']
                    product = nm[ip]['tcp'][port]['product']
                    version = nm[ip]['tcp'][port]['version']
                    print(f"{ip} {port} {name} {product} {version}")
                    if ip not in http_ip_list:
                        http_ip_list.append(ip)
                    if port not in http_port_list:
                        http_port_list.append((ip,port))


print("#############")
print("#############")
print("#############")
print(http_ip_list)
print(http_port_list)
                    
        