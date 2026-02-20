# 演習プログラム 24.7.3  YouTubeの文字起こし

from pathlib import Path
import yt_dlp
import whisper

def yt2srt(url):
    options = {
        'quiet': False, # True,
        'no_warnings': True,
        'outtmpl': 'downloaded_content.%(ext)s',
        'format': 'm4a/bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'm4a',
        }]
    }
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])

    files = list(Path().glob('downloaded_content.*'))
    file = str(files[0])
    # print(file)

    model = whisper.load_model('base')
    result = model.transcribe(file)
    func = whisper.utils.get_writer('srt', '.')
    func(result, 'audio')


if __name__ == '__main__':
    URL = 'https://www.youtube.com/watch?v=ssasz-84_v0'
    yt2srt(URL)
