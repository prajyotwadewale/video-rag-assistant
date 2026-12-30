import ollama
import chromadb

# =====================================
# CONFIGURATION
# =====================================

EMBEDDING_MODEL = "bge-m3"
LLM_MODEL = "qwen3:4b-instruct"

DATABASE_FOLDER = "chroma_db"
COLLECTION_NAME = "video_rag"

TOP_K = 5

# =====================================
# CONNECT TO CHROMADB
# =====================================

client = chromadb.PersistentClient(
    path=DATABASE_FOLDER
)

collection = client.get_collection(
    name=COLLECTION_NAME
)

print("RAG system initialized successfully!")
print("Total video chunks:", collection.count())


# =====================================
# RETRIEVAL FUNCTION
# =====================================

def retrieve_context(question):

    # Generate question embedding
    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=question
    )

    question_embedding = response.embeddings[0]

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(TOP_K, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    return results


# =====================================
# GENERATION FUNCTION
# =====================================

def generate_answer(question, results):

    context = ""

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    for i, (document, metadata) in enumerate(
        zip(documents, metadatas)
    ):

        context += f"""
[Source {i + 1}]

Video name: {metadata['video_name']}

Timestamp: {metadata['start_time']} to {metadata['end_time']} seconds

Transcript:
{document}

"""

    # System instructions
    system_prompt = """
You are a helpful Video RAG assistant.

Answer the user's question using ONLY the
provided video transcript context.

Rules:

1. Give answers in clear English.
2. Do not invent information.
3. Do not use outside knowledge.
4. If the context does not contain the answer,
   clearly say that the information was not found
   in the available videos.
5. Provide source references such as [Source 1].
6. Keep answers relevant and easy to understand.
7. Preserve important details from the transcripts.
"""

    user_prompt = f"""
Video transcript context:

{context}

User question:
{question}

Provide a clear answer based only on the context.
Mention the relevant source references.
"""

    # Generate answer using Qwen3
    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        options={
            "temperature": 0.2
        }
    )

    return response.message.content


# =====================================
# DISPLAY SOURCES
# =====================================

def display_sources(results):

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    print("\n========== SOURCES ==========")

    for i, metadata in enumerate(metadatas):

        print(f"\nSource {i + 1}")

        print("Video:", metadata["video_name"])

        print(
            "Timestamp:",
            metadata["start_time"],
            "-",
            metadata["end_time"],
            "seconds"
        )

        print("Distance:", round(distances[i], 4))


# =====================================
# MAIN CHAT LOOP
# =====================================

while True:

    question = input("\nAsk your video question (or type 'exit'): ")

    if question.lower().strip() == "exit":
        print("RAG system stopped.")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    print("\nSearching relevant video content...")

    results = retrieve_context(question)

    print("Generating answer...")

    answer = generate_answer(question, results)

    print("\n========== ANSWER ==========")

    print(answer)

    display_sources(results)

    print("\n============================")