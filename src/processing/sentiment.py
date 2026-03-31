import re
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()


def clean_text(text):
    text = str(text)
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"\n", " ", text)
    text = re.sub(r"[^a-záéíóúñü\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def get_sentiment_score(text):
    text = clean_text(text)
    score = analyzer.polarity_scores(text)
    return score["compound"]


def classify_sentiment(score, pos_th=0.05, neg_th=-0.05):
    if score >= pos_th:
        return "positivo"
    elif score <= neg_th:
        return "negativo"
    else:
        return "neutro"


def add_sentiment(df):
    df["clean_text"] = df["text"].apply(clean_text)
    df["sentiment_score"] = df["clean_text"].apply(get_sentiment_score)
    df["sentiment_label"] = df["sentiment_score"].apply(classify_sentiment)
    return df


def sentiment_distribution(df):
    return df["sentiment_label"].value_counts(normalize=True)


def polarization_index(df):
    return df["sentiment_score"].std()