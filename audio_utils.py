import os
import subprocess
import uuid

def download_youtube_audio(url: str) -> str:
    # Create storage directory
    os.makedirs("storage", exist_ok=True)

    # Generate a unique filename
    filename = f"{uuid.uuid4()}.mp3"
    mp3_path = os.path.join("storage", filename)

    # yt-dlp command to download audio as MP3
    command = [
        "yt-dlp",
        "--extract-audio",
        "--audio-format", "mp3",
        "-o", mp3_path,
        url
    ]

    try:
        subprocess.run(command, check=True)
        return mp3_path
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"yt-dlp failed: {e}")
