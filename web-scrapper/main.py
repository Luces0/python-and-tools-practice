import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup

response = requests.get("https://news.ycombinator.com/")
response.raise_for_status()
html = response.text

soup = BeautifulSoup(html, "html.parser")
titles = soup.find_all("span", class_="titleline")

headers = []
for title in titles:
    header = title.find("a").get_text()
    if header:
        headers.append(header)

with open(
    Path(__file__).parent / "titles.csv", "w", encoding="utf-8", newline=""
) as file:
    writer = csv.writer(file)
    writer.writerow(["title"])
    writer.writerows([[title] for title in headers[:10]])
