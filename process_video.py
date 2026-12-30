import os
import subprocess

# Define input and output folders
VIDEO_FOLDER = "videos"
AUDIO_FOLDER = "audio"

# Create audio folder if it doesn't exist
os.makedirs(AUDIO_FOLDER, exist_ok=True)

# Get all MP4 files
video_files = [
    file for file in os.listdir(VIDEO_FOLDER)
    if file.lower().endswith(".mp4")
]

print(f"Total videos found: {len(video_files)}")

# Convert each MP4 video into MP3
for video in video_files:

    input_path = os.path.join(VIDEO_FOLDER, video)

    # Generate output MP3 filename
    audio_name = os.path.splitext(video)[0] + ".mp3"
    output_path = os.path.join(AUDIO_FOLDER, audio_name)

    print(f"\nConverting: {video}")

    try:
        command = [
            "ffmpeg",
            "-i", input_path,
            "-vn",
            "-acodec", "libmp3lame",
            "-q:a", "2",
            "-y",
            output_path
        ]

        subprocess.run(
            command,
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True
        )

        print(f"Successfully converted: {audio_name}")

    except subprocess.CalledProcessError as e:
        print(f"Error converting {video}: {e.stderr}")

    except FileNotFoundError:
        print("FFmpeg not found. Check your PATH installation.")
        break

print("\nAll videos processed!")