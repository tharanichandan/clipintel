from app.services.instagram_service import (
    download_instagram_video,
    transcribe_video
)

url = input("Instagram URL: ")

video_file = download_instagram_video(url)

print("Video Downloaded:", video_file)

transcript = transcribe_video(video_file)

print("\nTRANSCRIPT:\n")
print(transcript)