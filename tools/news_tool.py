import requests
from config.settings import NEWS_API_KEY

def fetch_news(company):

    url=f"https://newsapi.org/v2/everything?q={company}&apiKey={NEWS_API_KEY}"

    response=requests.get(url).json()

    articles=[]

    for a in response["articles"][:5]:
        articles.append(a["title"])

    return articles