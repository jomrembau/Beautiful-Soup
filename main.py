import requests
from bs4 import BeautifulSoup

response = requests.get("https://news.ycombinator.com/news")
yc_webpage = response.text

soup = BeautifulSoup(yc_webpage, "html.parser")

titles_list = []
titles_links = []
upvote_list = []

titles = soup.find_all("span", class_="titleline")
upvote  = soup.find_all("span" , class_ = "score")

for x in upvote:
    x_split = x.text.split()[0]
    upvote_list.append(int(x_split))

for x in titles:
    a_tag = x.find("a")
    titles_list.append(a_tag.text)
    titles_links.append(a_tag['href'])

highest_index = upvote_list.index(max(upvote_list))

print(titles_list[highest_index])
print(titles_links[highest_index])
print(upvote_list[highest_index])