import requests
from bs4 import BeautifulSoup

url = 'https://stackoverflow.com/questions/tagged/python-requests'


for i in range(1,11):
    url2 = 'https://stackoverflow.com/questions/tagged/python-requests?tab=newest&page='+str(i)+'&pagesize=15'

    response = requests.get(url)

    parser = BeautifulSoup(response.text,'html.parser')

    questions = parser.find_all('div',{'class':'s-post-summary'})

    for q in questions:
        # print(q)
        title = q.find('h3',{'class':'s-post-summary--content-title'})
        print(title.text.strip())
        print('-------------------------')
        
        content = q.find('div',{'class':'s-post-summary--content-excerpt'})
        print(content.text.strip())

        time = q.find('span',{'class':'relativetime'})
        print(time['title'])

        print('-------------------------')
    print('content count:',str(i))




