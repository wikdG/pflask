from bs4 import BeautifulSoup
import requests


response = requests.get('https://')
yc_page = response.text

yc_soup = BeautifulSoup(yc_page, 'lxml')

titles = yc_soup.find_all(name='span', class_='titleline')
score = [int(score.get_text().split()[0]) for score in yc_soup.find_all(name='span', class_='score')]
title_text = []
title_links = []
points = []
for tag in titles:
    a_tag = tag.find('a')

    title_text.append(a_tag.get_text())
    title_links.append(a_tag.get("href"))
    points.append(score)

print(title_text)
print(title_links)
print(points)