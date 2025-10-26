import requests

url = 'https://10.10.10.10/login.php'

data = {'username:':'admin','password':'password','Login':'Login'}

try:
    r = requests.post(url,data=data,allow_redirects=True)
    print(r.status_code)
    print(r.text)
    
except Exception as e:
    print(e)
    pass



"""
Output:
200
<!DOCTYPE html>
        <html lang="tr">
        <head>
        <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />

...

"""
