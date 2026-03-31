import pandas as pd


def add_interaction(df):
    df["interaction"] = df["likes"] + df["retweets"]
    return df


def compute_tweet_volume(df):
    return len(df)


def compute_interaction_rate(df):
    return df["interaction"].mean()


def compute_polarization(df):
    return df["sentiment"].std()


def aggregate_by_time(df):
    df["date"] = pd.to_datetime(df["date"])
    df["week"] = df["date"].dt.to_period("W")

    grouped = df.groupby("week").agg({
        "sentiment": "mean",
        "interaction": "mean",
        "text": "count"
    }).rename(columns={
        "text": "tweet_volume"
    })

    return grouped.reset_index()

def aggregate_electoral(df):
    df["date"] = pd.to_datetime(df["date"])
    df["week"] = df["date"].dt.to_period("W")

    grouped = df.groupby("week").agg({
        "sentiment_score": "mean",
        "interaction": "mean",
        "text": "count"
    }).rename(columns={
        "text": "tweet_volume"
    })

    return grouped.reset_index()