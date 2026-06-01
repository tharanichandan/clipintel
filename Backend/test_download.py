from app.services.instagram_service import download_instagram_video

url = input("Instagram URL: ")

file_path = download_instagram_video(url)

print(file_path)