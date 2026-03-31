import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans


def detect_narratives(df, n_topics=3):
    texts = df["clean_text"].fillna("")

    vectorizer = TfidfVectorizer(
        max_features=1000,
        stop_words="spanish"
    )

    X = vectorizer.fit_transform(texts)

    kmeans = KMeans(n_clusters=n_topics, random_state=42)
    df["topic"] = kmeans.fit_predict(X)

    return df, kmeans, vectorizer


def get_top_words_per_topic(model, vectorizer, n_words=10):
    words = vectorizer.get_feature_names_out()
    topics = []

    for i, center in enumerate(model.cluster_centers_):
        top_words = [words[j] for j in center.argsort()[-n_words:]]
        topics.append((i, top_words))

    return topics
