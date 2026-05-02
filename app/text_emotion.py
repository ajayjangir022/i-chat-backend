from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def predict_text_emotion(text):
    sentiment = analyzer.polarity_scores(text)
    comp = sentiment["compound"]

    if comp >= 0.4:
        return "happy"
    elif comp <= -0.4:
        return "angry"
    else:
        return "neutral"