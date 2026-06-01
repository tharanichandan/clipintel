import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import re


def extract_video_id(url: str) -> str | None:
    patterns = [
        r"v=([0-9A-Za-z_-]{11})",
        r"youtu\.be/([0-9A-Za-z_-]{11})",
        r"youtube\.com/shorts/([0-9A-Za-z_-]{11})",
        r"youtube\.com/embed/([0-9A-Za-z_-]{11})",
        r"^([0-9A-Za-z_-]{11})$",
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)

    return None


def get_transcript(url: str) -> str:
    video_id = extract_video_id(url)
    if not video_id:
        raise ValueError("Could not extract YouTube video ID from URL")

    api = YouTubeTranscriptApi()

    try:
        fetched = api.fetch(video_id, languages=["en"])
        return " ".join(snippet.text for snippet in fetched)
    except (TranscriptsDisabled, NoTranscriptFound):
        raise ValueError("Transcript not available for this video")


def get_video_metadata(url: str):
    ydl_opts = {
        "quiet": True,
        "skip_download": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

        likes = info.get("like_count") or 0
        comments = info.get("comment_count") or 0
        views = info.get("view_count") or 1

        engagement_rate = ((likes + comments) / views) * 100

        return {
            "title": info.get("title"),
            "views": views,
            "likes": likes,
            "comments": comments,
            "creator": info.get("channel"),
            "duration": info.get("duration"),
            "upload_date": info.get("upload_date"),
            "engagement_rate": round(engagement_rate, 2)
        }