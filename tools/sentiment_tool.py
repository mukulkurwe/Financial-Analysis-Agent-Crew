from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer=SentimentIntensityAnalyzer()

def analyze_sentiment(news):

    scores=[]

    for n in news:

        s=analyzer.polarity_scores(n)

        scores.append(s["compound"])

    return sum(scores)/len(scores)