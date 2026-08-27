import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://www.uta-net.com"

# ① 曲一覧ページから曲名とURLを取得
def fetch_song_list():
    url = "https://www.uta-net.com/artist/21731/"
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "html.parser")

    songs = []

    # 曲一覧テーブルのリンクをすべて取得
    for a in soup.select("td.side.td1 a"):
        title = a.get_text(strip=True)
        link = BASE_URL + a["href"]
        songs.append({"title": title, "url": link})

    return songs

# ② 曲ページから歌詞を取得
def fetch_lyrics(song_url):
    res = requests.get(song_url)
    soup = BeautifulSoup(res.text, "html.parser")

    # 歌詞は <div id="kashi_area"> に入っている
    lyrics_tag = soup.select_one("#kashi_area")
    if lyrics_tag:
        lyrics = lyrics_tag.get_text("\n", strip=True)
    else:
        lyrics = ""

    return lyrics

# ③ 40曲を集めてCSVに保存
def main():
    songs = fetch_song_list()
    rows = []

    for song in songs[:40]:  # 40曲だけ
        print(f"取得中: {song['title']}")
        lyrics = fetch_lyrics(song["url"])
        rows.append({
            "title": song["title"],
            "lyrics": lyrics
        })
        time.sleep(1)  # サーバー負荷対策

    df = pd.DataFrame(rows)
    df.to_csv("step-01/songs.csv", index=False)
    print("CSV保存完了: step-01/songs.csv")

if __name__ == "__main__":
    main()
