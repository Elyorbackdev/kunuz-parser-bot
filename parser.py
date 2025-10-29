import requests
import bs4


url = 'https://kun.uz/'

response = requests.get(url)
response.raise_for_status()

html = response.text
soup = bs4.BeautifulSoup(html, 'html.parser')
kun_content = soup.find('div', class_='main')
main = kun_content.find('main')
container = main.find('div', class_='container')
main_news = container.find('div', class_='main-news')
main_news_left = main_news.find('div', class_='main-news__left')
main_news_left_hero = main_news_left.find('div', class_='main-news__left-hero')
main_news_left_hero_content = main_news_left_hero.find('div', class_='main-news__left-hero-content')
a = main_news_left_hero_content.find('a')



title = a.find('h3', class_='main-news__left-hero-title').get_text(strip=True)
description = a.find('p', class_='main-news__left-hero-text').get_text(strip=True)
link = main_news_left_hero_content.find('a').get('href')


context = {
    'title':title,
    'description':description,
    'link':url+link,
}
print(context)