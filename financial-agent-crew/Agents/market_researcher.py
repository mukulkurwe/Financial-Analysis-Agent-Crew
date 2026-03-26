from tools.news_tool import get_news
from tools.sentiment_tool import analyze_sentiment

class MarketResearcher:

    def run(self, company):

        news = get_news(company)

        sentiment = analyze_sentiment(news)

        return {
            "news": news,
            "sentiment": sentiment
        }