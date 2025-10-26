# allow_redirects=True: follow redirects (like HTTP to HTTPS)
# allow_redirects=False: do not follow redirects (stay on HTTP)

# status_code = shows the HTTP response code from the server
 
# text = shows the full content of the page (HTML, JSON, etc.)

# headers = shows metadata about the response
# example: server type, content-type, date, etc.

# date = shows the server's response date and time

# timeout = sets how many seconds to wait for a response
# if server is slow, and time is over → raises Timeout error


import requests

url = 'https://halilibrahimkaya.net/'
headers = {'user-agent': 'btk-akademi/1.1.1'}


r = requests.get(url, headers=headers, allow_redirects=True, timeout=2) # # send a GET request to the URL with custom headers



print(r.status_code)  

# print(r.text) 


# print(r.headers)  


print()
print(r.headers['date'])  


"""
Output:
200

Tue, 22 Jul 2025 08:45:44 GMT
"""
