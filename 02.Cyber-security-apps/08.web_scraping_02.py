import requests
from bs4 import BeautifulSoup

url = 'https://www.halilibrahimkaya.net/'
response = requests.get(url)
parser = BeautifulSoup(response.text, 'html.parser')

# Birden fazla "posts" bloğu varsa hepsini al
writings = parser.find_all("div", {"class":"posts"})

for w in writings:
    posts = w.find_all("div", {"class":"post"})
    for post in posts:
        title = post.find("h3", {"class":"post-title"})
        description = post.find("p", {"class":"post-excerpt"})
        print(title.text.strip())
        print(description.text.strip())
        print("#############################")
