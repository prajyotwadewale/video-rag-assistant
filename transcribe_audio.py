import whisper
import os
import json

# Define folders
AUDIO_FOLDER = "audio"
TRANSCRIPT_FOLDER = "transcripts"

# Create transcript folder
os.makedirs(TRANSCRIPT_FOLDER, exist_ok=True)

# Load Whisper model
print("Loading Whisper model...")

model = whisper.load_model("small")

print("Whisper model loaded successfully!")

# Get all MP3 files
audio_files = [
    file for file in os.listdir(AUDIO_FOLDER)
    if file.lower().endswith(".mp3")
]

print(f"Total audio files found: {len(audio_files)}")

# Process each audio file
for audio_file in audio_files:

    audio_path = os.path.join(AUDIO_FOLDER, audio_file)

    print(f"\nTranslating: {audio_file}")

    # Translate Hindi speech into English
    result = model.transcribe(
        audio_path,
        language="hi",
        task="translate",
        fp16=False
    )

    filename = os.path.splitext(audio_file)[0]

    # Save English transcript
    txt_path = os.path.join(
        TRANSCRIPT_FOLDER,
        filename + ".txt"
    )

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(result["text"])

    # Save timestamped English transcript
    json_path = os.path.join(
        TRANSCRIPT_FOLDER,
        filename + ".json"
    )

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            result["segments"],
            f,
            ensure_ascii=False,
            indent=4
        )

    print(f"Translation completed: {filename}")

print("\nAll Hindi audio files translated into English!")