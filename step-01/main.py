import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

AUTH = ("dis", "python8282")
BASE = "https://d5aeutyok2xy3.cloudfront.net/"
ARTIST_URL = BASE + "artists/01.html"

def get_soup(url):
    res = requests.get(url, auth=AUTH)
    res.raise_for_status()
    return BeautifulSoup(res.content, "lxml")

def main():
    soup = get_soup(ARTIST_URL)

    # 曲リンクを正しく生成
    song_links = []
    for a in soup.select(".song-link"):
        href = a.get("href")              # ../songs/001.html
        href = href.replace("../", "")    # songs/001.html に変換
        song_links.append(BASE + href)    # https://.../songs/001.html

    titles = []
    lyrics_list = []

    for url in song_links:
        time.sleep(1)
        song_soup = get_soup(url)

        # 曲名
        title = song_soup.select_one("h1.title").get_text(strip=True)

        # 歌詞
        lyric_container = song_soup.select_one("div.lyric")
        verses = lyric_container.select("p.verse")
        lyric_text = "\n".join(v.get_text(strip=True) for v in verses)

        titles.append(title)
        lyrics_list.append(lyric_text)

        print(f"取得中: {title}")

    df = pd.DataFrame({"title": titles, "lyrics": lyrics_list})
    df.to_csv("step-01/songs.csv", index=False, encoding="utf-8")

    print("CSV保存完了: step-01/songs.csv")

if __name__ == "__main__":
    main()
