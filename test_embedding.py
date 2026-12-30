import ollama

print("Connecting to BGE-M3...")

response = ollama.embed(
    model="bge-m3",
    input="What is artificial intelligence?"
)

embedding = response.embeddings[0]

print("\nEmbedding generated successfully!")
print("Embedding dimensions:", len(embedding))
print("First 10 values:", embedding[:10])