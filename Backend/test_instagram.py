from app.services.instagram_service import get_instagram_metadata

url = input("Instagram URL: ")

data = get_instagram_metadata(url)

print(data)