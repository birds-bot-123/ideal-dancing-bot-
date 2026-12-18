import os
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

with open("title.txt", "r") as f:
    title = f.read().strip()
with open("description.txt", "r") as f:
    description = f.read().strip()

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
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}
    },
    media_body=MediaFileUpload("final_8h.mp4", resumable=True, chunksize=1024*1024*8)
)
response = request.execute()
print("Uploaded! Video ID:", response["id"])
