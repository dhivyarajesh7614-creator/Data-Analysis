
import re
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from nrclex import NRCLex

# Initialize VADER
def get_analyzer():
    try:
        nltk.data.find("sentiment/vader_lexicon.zip")
    except LookupError:
        nltk.download("vader_lexicon")

    return SentimentIntensityAnalyzer()


analyzer = get_analyzer()

# Clean text
def clean_text(text):
    if not isinstance(text, str):
        return ""

    text = re.sub(r"https?://\S+|www\.\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = text.replace("&amp;", "and")
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# Sentiment classification
def analyze_sentiment(text):

    cleaned = clean_text(text)

    if not cleaned:
        return {
            "negative_score": 0,
            "neutral_score": 0,
            "positive_score": 0,
            "compound_score": 0,
            "predicted_sentiment": "neutral"
        }

    scores = analyzer.polarity_scores(cleaned)

    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "positive"

    elif compound <= -0.05:
        sentiment = "negative"

    else:
        sentiment = "neutral"

    return {
        "negative_score": scores["neg"],
        "neutral_score": scores["neu"],
        "positive_score": scores["pos"],
        "compound_score": compound,
        "predicted_sentiment": sentiment
    }


# Emotion detection using NRC Lexicon
EMOTIONS = [
    "anger",
    "anticipation",
    "disgust",
    "fear",
    "joy",
    "sadness",
    "surprise",
    "trust"
]


def detect_emotions(text):

    cleaned = clean_text(text)

    try:
        emotion_data = NRCLex(cleaned)
        raw = emotion_data.raw_emotion

        result = {
            emotion: raw.get(emotion, 0)
            for emotion in EMOTIONS
        }

        detected = {
            key: value
            for key, value in result.items()
            if value > 0
        }

        result["dominant_emotion"] = (
            max(detected, key=detected.get)
            if detected else "none"
        )

        return result

    except Exception:

        result = {
            emotion: 0
            for emotion in EMOTIONS
        }

        result["dominant_emotion"] = "none"

        return result
