import os
import json

# Define folders
TRANSCRIPT_FOLDER = "transcripts"
CHUNK_FOLDER = "chunks"

# Chunk settings
CHUNK_DURATION = 30
OVERLAP = 5

# Create chunks folder
os.makedirs(CHUNK_FOLDER, exist_ok=True)

# Get all JSON transcript files
json_files = [
    file for file in os.listdir(TRANSCRIPT_FOLDER)
    if file.endswith(".json")
]

all_chunks = []

print(f"Total transcript files found: {len(json_files)}")

# Process each transcript
for json_file in json_files:

    json_path = os.path.join(TRANSCRIPT_FOLDER, json_file)

    # Load transcript
    with open(json_path, "r", encoding="utf-8") as f:
        segments = json.load(f)

    if not segments:
        print(f"Skipping empty transcript: {json_file}")
        continue

    video_name = os.path.splitext(json_file)[0]

    # Find total duration
    total_duration = segments[-1]["end"]

    start_time = 0
    chunk_number = 1

    # Create chunks with overlap
    while start_time < total_duration:

        end_time = start_time + CHUNK_DURATION

        # Select segments within the time range
        selected_segments = [
            segment for segment in segments
            if segment["start"] < end_time
            and segment["end"] > start_time
        ]

        if selected_segments:

            # Combine segment text
            chunk_text = " ".join(
                segment["text"].strip()
                for segment in selected_segments
            )

            chunk = {
                "chunk_id": f"{video_name}_chunk_{chunk_number}",
                "video_name": video_name,
                "start_time": selected_segments[0]["start"],
                "end_time": selected_segments[-1]["end"],
                "text": chunk_text
            }

            all_chunks.append(chunk)

            print(
                f"Created {chunk['chunk_id']}"
            )

            chunk_number += 1

        # Move forward with overlap
        start_time += CHUNK_DURATION - OVERLAP

# Save all chunks into one JSON file
output_path = os.path.join(
    CHUNK_FOLDER,
    "all_chunks.json"
)

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(
        all_chunks,
        f,
        ensure_ascii=False,
        indent=4
    )

print("\nChunking completed successfully!")
print(f"Total chunks created: {len(all_chunks)}")
print(f"Output saved at: {output_path}")