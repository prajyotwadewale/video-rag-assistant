import chromadb
import numpy as np
import json
import os

# File paths
EMBEDDING_FILE = "embeddings/embeddings.npy"
METADATA_FILE = "embeddings/chunk_metadata.json"
DATABASE_FOLDER = "chroma_db"

# Load embeddings
embeddings = np.load(EMBEDDING_FILE)

# Load chunk metadata
with open(METADATA_FILE, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Embeddings loaded:", embeddings.shape)
print("Metadata loaded:", len(chunks))

# Connect to persistent ChromaDB
client = chromadb.PersistentClient(
    path=DATABASE_FOLDER
)

# Create or access collection
collection = client.get_or_create_collection(
    name="video_rag",
    metadata={"hnsw:space": "cosine"}
)

# Extract data
ids = [chunk["chunk_id"] for chunk in chunks]

documents = [
    chunk["text"] for chunk in chunks
]

metadatas = [
    {
        "video_name": chunk["video_name"],
        "start_time": chunk["start_time"],
        "end_time": chunk["end_time"]
    }
    for chunk in chunks
]

# Store embeddings and metadata
collection.upsert(
    ids=ids,
    embeddings=embeddings.tolist(),
    documents=documents,
    metadatas=metadatas
)

print("\n================================")
print("CHROMADB STORAGE COMPLETED!")
print("================================")

print("Total records stored:", collection.count())
print("Collection name: video_rag")
print("Database location:", DATABASE_FOLDER)