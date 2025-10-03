import yt_dlp
import os

url = input("URL: ").strip()
download_p = "/Users/satvikpandey/ytdownloads"
os.makedirs(download_p, exist_ok=True)


ydl_opts = {
    'format': 'best[ext=mp4][filesize<400M]/best[ext=mp4]/best',
    'outtmpl': os.path.join(download_p, '%(title)s [%(id)s].%(ext)s'),
}

try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"Fetching video info for: {url}")
        ydl.extract_info(url, download=True)
        print("\nDownload complete!")

except Exception as e:
    print(f"\nAn error occurred: {e}")