import paramiko


def sendCommand(command):
    stind, stdout, stderr = ssh.exec_command(command)
    cmd_output = stdout.read()
    print("<<",cmd_output.decode())



ssh = paramiko.SSHClient()

ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy) # Connect even if the server is not in known_hosts

ip = '172.16.118.129'
port = 22

username = 'msfadmin'
password = 'msfadmin'

ssh.connect(ip,port=port,username=username,password=password)

command = 'whoami'
while command.lower().strip() != "quit":
    if(command != ""):
        sendCommand(command)
    command = input(">>")






