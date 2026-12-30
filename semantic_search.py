import ollama
import chromadb

# Configuration
MODEL_NAME = "bge-m3"
DATABASE_FOLDER = "chroma_db"
COLLECTION_NAME = "video_rag"

# Connect to ChromaDB
client = chromadb.PersistentClient(
    path=DATABASE_FOLDER
)

collection = client.get_collection(
    name=COLLECTION_NAME
)

print("Connected to ChromaDB successfully!")
print("Total stored chunks:", collection.count())


def search_videos(question, top_k=5):

    # Convert user question into embedding
    response = ollama.embed(
        model=MODEL_NAME,
        input=question
    )

    question_embedding = response.embeddings[0]

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    print("\n========== SEARCH RESULTS ==========")
    print("Question:", question)

    for i in range(len(results["documents"][0])):

        document = results["documents"][0][i]
        metadata = results["metadatas"][0][i]
        distance = results["distances"][0][i]

        print(f"\nResult {i + 1}")
        print("------------------------------------")

        print("Video:", metadata["video_name"])
        print("Start time:", metadata["start_time"], "seconds")
        print("End time:", metadata["end_time"], "seconds")

        print("Cosine distance:", round(distance, 4))

        print("\nRelevant text:")
        print(document)


# Interactive question-answer search
while True:

    question = input("\nAsk a question (or type 'exit'): ")

    if question.lower().strip() == "exit":
        print("Search stopped.")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    search_videos(question)