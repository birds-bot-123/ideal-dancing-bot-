import os
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

with open("title.txt", "r") as f:
    title = f.read().strip()
with open("description.txt", "r") as f:
    description = f.read().strip()

# Agli subah 4 AM Pakistan Time nikalna
pkt = ZoneInfo("Asia/Karachi")
now_pkt = datetime.now(pkt)
publish_pkt = now_pkt.replace(hour=4, minute=0, second=0, microsecond=0)
if now_pkt >= publish_pkt:
    publish_pkt = publish_pkt + timedelta(days=1)

# YouTube ko UTC time chahiye
publish_at = publish_pkt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
print("Video is waqt publish hogi:", publish_pkt)

creds = Credentials(
    None,
    refresh_token=os.environ.get("REFRESH_TOKEN"),
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ.get("CLIENT_ID"),
    client_secret=os.environ.get("CLIENT_SECRET"),
)
youtube = build("youtube", "v3", credentials=creds)
request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": title,
            "description": description,
            "tags": ["relaxing", "sleepmusic", "studymusic", "calm", "relaxingsounds", "chill music", "dancing music", "lofi"],
            "categoryId": "10",
            "defaultLanguage": "en",
        },
        "status": {"privacyStatus": "private", "publishAt": publish_at, "selfDeclaredMadeForKids": False}
    },
    media_body=MediaFileUpload("final_8h.mp4", resumable=True, chunksize=1024*1024*8)
)
response = request.execute()
print("Uploaded! Video ID:", response["id"])
