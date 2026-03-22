from googleapiclient.discovery import build
import pandas as pd
from tqdm import tqdm
import time
import re
from urllib.parse import urlparse, parse_qs

# ---------------------------
# URL'den video ID çıkar
# ---------------------------
def extract_video_id(url: str) -> str:
    m = re.search(r'(?:youtu\.be/|v=|/v/|embed/)([A-Za-z0-9_-]{11})', url)
    if m:
        return m.group(1)
    parsed = urlparse(url)
    q = parse_qs(parsed.query)
    if 'v' in q:
        return q['v'][0]
    raise ValueError("Video ID bulunamadı.")


# ---------------------------
# YouTube API'den yorum çek
# ---------------------------
def fetch_comments_api(api_key: str, video_id: str, max_comments: int = 1000):
    youtube = build('youtube', 'v3', developerKey=api_key)
    comments = []
    page_token = None
    fetched = 0

    pbar = tqdm(total=max_comments, desc="Yorum çekiliyor", unit="yorum")

    while True:
        res = youtube.commentThreads().list(
            part='snippet,replies',
            videoId=video_id,
            maxResults=100,
            pageToken=page_token,
            textFormat='plainText'
        ).execute()

        items = res.get('items', [])
        for item in items:
            s = item['snippet']['topLevelComment']['snippet']
            comments.append({
                'author': s.get('authorDisplayName'),
                'text': s.get('textDisplay'),
                'like_count': s.get('likeCount'),
                'published_at': s.get('publishedAt')
            })

            fetched += 1
            pbar.update(1)
            if fetched >= max_comments:
                pbar.close()
                return comments

        page_token = res.get('nextPageToken')
        if not page_token:
            break

        time.sleep(0.1)

    pbar.close()
    return comments


# ---------------------------
# Excel'e kaydet
# ---------------------------
def save_to_excel(comments, out="comments.xlsx"):
    df = pd.DataFrame(comments)
    df.to_excel(out, index=False)
    print(f"{len(comments)} yorum kaydedildi → {out}")


# ---------------------------
# ANA ÇALIŞMA
# ---------------------------
if __name__ == "__main__":
    video_url = input("YouTube video URL: ")
    api_key = input("API KEY: ")
    count = int(input("Kaç yorum çekilsin? (ör: 10000): "))

    video_id = extract_video_id(video_url)
    comments = fetch_comments_api(api_key, video_id, max_comments=count)
    save_to_excel(comments)

