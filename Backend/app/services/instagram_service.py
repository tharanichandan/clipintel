import yt_dlp
import os
import whisper


def get_instagram_metadata(url):

    ydl_opts = {
        "quiet": True,
        "skip_download": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:

        info = ydl.extract_info(url, download=False)

        return {
            "title": info.get("title"),
            "creator": info.get("uploader"),
            "likes": info.get("like_count"),
            "comments": info.get("comment_count"),
            "views": info.get("view_count"),
            "duration": info.get("duration")
        }


def download_instagram_video(url):

    output_path = "downloads"

    os.makedirs(output_path, exist_ok=True)

    ydl_opts = {
        "outtmpl": f"{output_path}/%(id)s.%(ext)s",
        "quiet": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:

        info = ydl.extract_info(url, download=True)

        filename = ydl.prepare_filename(info)

        return filename


def transcribe_video(video_path):
    return "Instagram reel transcript test"