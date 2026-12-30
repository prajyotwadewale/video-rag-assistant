import json
import os
import numpy as np
import ollama

# Configuration
CHUNK_FILE = "chunks/all_chunks.json"
OUTPUT_FOLDER = "embeddings"
MODEL_NAME = "bge-m3"
BATCH_SIZE = 16

# Create output folder
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Load transcript chunks
with open(CHUNK_FILE, "r", encoding="utf-8") as file:
    chunks = json.load(file)

# Remove empty chunks
chunks = [
    chunk for chunk in chunks
    if chunk["text"].strip()
]

print(f"Total chunks loaded: {len(chunks)}")

# Extract text from chunks
texts = [chunk["text"] for chunk in chunks]

# Generate embeddings
all_embeddings = []

print("\nGenerating embeddings using BGE-M3...\n")

for i in range(0, len(texts), BATCH_SIZE):

    batch = texts[i:i + BATCH_SIZE]

    response = ollama.embed(
        model=MODEL_NAME,
        input=batch
    )

    all_embeddings.extend(response.embeddings)

    print(
        f"Processed {min(i + BATCH_SIZE, len(texts))}"
        f" / {len(texts)} chunks"
    )

# Convert embeddings into NumPy array
embeddings = np.array(all_embeddings, dtype=np.float32)

# Save embeddings
embedding_path = os.path.join(
    OUTPUT_FOLDER,
    "embeddings.npy"
)

np.save(embedding_path, embeddings)

# Save chunk metadata
metadata_path = os.path.join(
    OUTPUT_FOLDER,
    "chunk_metadata.json"
)

with open(metadata_path, "w", encoding="utf-8") as file:
    json.dump(chunks, file, ensure_ascii=False, indent=4)

# Final output
print("\n================================")
print("EMBEDDING GENERATION COMPLETED!")
print("================================")

print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("Embedding dimensions:", embeddings.shape[1])

print("\nSaved files:")
print(embedding_path)
print(metadata_path)