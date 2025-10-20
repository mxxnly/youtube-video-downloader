import yt_dlp

url = input("Enter YouTube video URL: ")

ydl_opts = {
    'outtmpl': 'downloads/%(title)s.%(ext)s',  # save to 'downloads/' folder
    'format': 'best',
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])