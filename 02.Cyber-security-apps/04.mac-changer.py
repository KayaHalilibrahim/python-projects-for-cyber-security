import random
import subprocess
import re  # regex
charlist = ["0","1","2","3","4","5","6","7","8","9","A","B","C","D","E","F"]


a = random.choice(charlist)

print(a)

newMac = ""

for i in range(12):
    newMac = newMac+random.choice(charlist)
# print(newMac)

ifconfigResult = subprocess.check_output("/sbin/ifconfig wlp2s0", shell=True).decode()
print(ifconfigResult)

oldMac = re.search("ether (.+) ",ifconfigResult).group().split(" ")[1]
# print(oldMac)

oldMac = re.search("ether (.+?)txqueuelen",ifconfigResult).group(1).strip()
# print(oldMac)


subprocess.check_output("/sbin/ifconfig wlp2s0 down",shell=True)
subprocess.check_output("/sbin/ifconfig wlp2s0 hw ether"+newMac,shell=True)
subprocess.check_output("/sbin/ifconfig wlp2s0 up",shell=True)

print("Old Mac: ",oldMac)
print("New Mac: ",newMac)



