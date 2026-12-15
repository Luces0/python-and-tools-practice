import csv

import requests
from bs4 import BeautifulSoup

html = requests.get('https://news.ycombinator.com/').text
soup = BeautifulSoup(html, "html.parser")
titels = soup.findAll('span', class_='titleline')
headers = []
for title in titels:
    header = title.find('a').get_text()
    if header:
        headers.append(header)

for i in headers:
    print(i)