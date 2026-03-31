import time
import random
import os
import re
import pandas as pd
from playwright.sync_api import sync_playwright
from urllib.parse import quote

EDGE_PATH = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
USER_DATA_DIR = "C:/Users/toby7/AppData/Local/Microsoft/Edge/User Data"

DATA_PATH = "data/raw/tweets.csv"


def human_delay(a=2, b=5):
    time.sleep(random.uniform(a, b))


def parse_number(x):
    if x is None:
        return 0
    x = str(x).replace(",", "").strip()
    if "K" in x:
        return float(x.replace("K", "")) * 1000
    if "M" in x:
        return float(x.replace("M", "")) * 1_000_000
    try:
        return float(x)
    except:
        return 0


def clean_text(text):
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"\n", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def load_existing_keys():
    if not os.path.exists(DATA_PATH):
        return set()
    df = pd.read_csv(DATA_PATH)
    df["text"] = df["text"].astype(str).str.strip()
    df["date"] = df["date"].astype(str).str.strip()
    df["handle"] = df["handle"].astype(str).str.strip()
    return set(zip(df["text"], df["date"], df["handle"]))


def scrape_tweets(query, max_new_tweets=20):
    existing_keys = load_existing_keys()
    print(f"Tweets ya en base de datos: {len(existing_keys)}")

    data = []
    seen_keys = set()

    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            executable_path=EDGE_PATH,
            headless=False,
            args=["--start-maximized"]
        )

        page = browser.new_page()
        page.goto("https://x.com/home")
        human_delay(5, 8)

        encoded_query = quote(query)
        search_url = f"https://x.com/search?q={encoded_query}&src=typed_query&f=live"
        page.goto(search_url)
        human_delay(6, 10)  

        no_new_tweets_count = 0  

        while len(data) < max_new_tweets:
            tweets = page.query_selector_all("article")
            print(f"  Artículos visibles en pantalla: {len(tweets)}")

            nuevos_este_scroll = 0

            for tweet in tweets:
                try:
                    username_elem = tweet.query_selector('div[dir="ltr"] span')
                    username = username_elem.inner_text() if username_elem else ""

                    handle_elem = tweet.query_selector('a[href*="/status"]')
                    handle = ""
                    if handle_elem:
                        href = handle_elem.get_attribute("href")
                        if href:
                            handle = href.split("/")[1]

                    text_elem = tweet.query_selector('div[data-testid="tweetText"]')
                    text = text_elem.inner_text() if text_elem else ""
                    text = clean_text(text)

                    time_elem = tweet.query_selector("time")
                    date = time_elem.get_attribute("datetime") if time_elem else ""

                    likes_elem = tweet.query_selector('[data-testid="like"]')
                    likes = parse_number(likes_elem.inner_text()) if likes_elem else 0

                    rt_elem = tweet.query_selector('[data-testid="retweet"]')
                    retweets = parse_number(rt_elem.inner_text()) if rt_elem else 0

                    if text == "":
                        continue

                    key = (text.strip(), str(date).strip(), handle.strip())

                    if key in existing_keys or key in seen_keys:
                        continue

                    seen_keys.add(key)
                    nuevos_este_scroll += 1
                    data.append({
                        "username": username,
                        "handle": handle,
                        "date": date,
                        "text": text,
                        "likes": likes,
                        "retweets": retweets
                    })
                    print(f"  [{len(data)}/{max_new_tweets}] Tweet nuevo: @{handle}")

                    if len(data) >= max_new_tweets:
                        break

                except Exception:
                    continue

            if len(data) >= max_new_tweets:
                break

            for _ in range(3):
                page.mouse.wheel(0, random.randint(800, 1200))
                time.sleep(0.5)

            human_delay(3, 5)

            if nuevos_este_scroll == 0:
                no_new_tweets_count += 1
                print(f"  Sin tweets nuevos en este scroll ({no_new_tweets_count}/10)...")
            else:
                no_new_tweets_count = 0

            if no_new_tweets_count >= 10:
                print("No hay más tweets nuevos disponibles.")
                break

        browser.close()

    print(f"Scraping terminado: {len(data)} tweets nuevos recolectados.")

    if not data:
        return pd.DataFrame(columns=["username", "handle", "date", "text", "likes", "retweets"])

    return pd.DataFrame(data)


def normalize_df(df):
    df["text"] = df["text"].astype(str).str.strip()
    df["date"] = df["date"].astype(str).str.strip()
    df["handle"] = df["handle"].astype(str).str.strip()
    df["username"] = df["username"].astype(str).str.strip()
    df["likes"] = pd.to_numeric(df["likes"], errors="coerce").fillna(0)
    df["retweets"] = pd.to_numeric(df["retweets"], errors="coerce").fillna(0)
    return df


def save_tweets(new_df):
    os.makedirs("data/raw", exist_ok=True)

    if new_df.empty:
        print("No se encontraron tweets nuevos para guardar.")
        return

    new_df = normalize_df(new_df)

    if os.path.exists(DATA_PATH):
        existing_df = pd.read_csv(DATA_PATH)
        existing_df = normalize_df(existing_df)
        combined_df = pd.concat([existing_df, new_df], ignore_index=True)
        print(f"Se agregaron {len(new_df)} tweets nuevos al CSV.")
    else:
        combined_df = new_df
        print(f"CSV creado con {len(combined_df)} tweets.")

    combined_df.to_csv(DATA_PATH, index=False, encoding="utf-8")


if __name__ == "__main__":
    query = "elecciones Colombia since:2022-01-01 until:2022-12-31 lang:es"
    df_new = scrape_tweets(query, max_new_tweets=20)
    save_tweets(df_new)