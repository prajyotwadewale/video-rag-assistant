import streamlit as st
import ollama
import chromadb

# ==========================================
# CONFIGURATION
# ==========================================

EMBEDDING_MODEL = "bge-m3"
LLM_MODEL = "qwen3:4b-instruct"

DATABASE_FOLDER = "chroma_db"
COLLECTION_NAME = "video_rag"

TOP_K = 5


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Video RAG Assistant",
    page_icon="🎬",
    layout="wide"
)


# ==========================================
# CONNECT TO CHROMADB
# ==========================================

@st.cache_resource
def load_database():

    client = chromadb.PersistentClient(
        path=DATABASE_FOLDER
    )

    collection = client.get_collection(
        name=COLLECTION_NAME
    )

    return collection


collection = load_database()


# ==========================================
# RETRIEVAL FUNCTION
# ==========================================

def retrieve_context(question):

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=question
    )

    question_embedding = response.embeddings[0]

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(TOP_K, collection.count()),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    return results


# ==========================================
# GENERATION FUNCTION
# ==========================================

def generate_answer(question, results):

    context = ""

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    for i, (document, metadata) in enumerate(
        zip(documents, metadatas)
    ):

        context += f"""
[Source {i + 1}]

Video: {metadata['video_name']}

Timestamp: {metadata['start_time']} to {metadata['end_time']} seconds

Transcript:
{document}

"""

    system_prompt = """
You are a helpful Video RAG assistant.

Answer questions using ONLY the provided
video transcript context.

Rules:

1. Answer in clear English.
2. Do not invent information.
3. Do not use outside knowledge.
4. If the answer is unavailable in the context,
   clearly say so.
5. Cite supporting sources using [Source 1],
   [Source 2], etc.
6. Include relevant video names and timestamps
   in your answer when possible.
7. Be clear, accurate and concise.
"""

    user_prompt = f"""
Context:

{context}

Question:

{question}

Answer using only the context.
"""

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


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("🎬 Video RAG Assistant")

st.markdown(
    """
    Ask questions about your videos using AI.

    Get meaningful answers directly from video
    transcripts, along with source names and timestamps.
    """
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.header("About the Project")

    st.write(
        "An AI-powered Video Question Answering "
        "system using Retrieval-Augmented Generation."
    )

    st.divider()

    st.subheader("Technology Stack")

    st.write("🎤 Whisper - Transcription and translation")
    st.write("🧠 BGE-M3 - Embeddings")
    st.write("🗄️ ChromaDB - Vector database")
    st.write("🤖 Qwen3 - Answer generation")
    st.write("🌐 Streamlit - User interface")

    st.divider()

    st.metric(
        "Indexed Video Chunks",
        collection.count()
    )

    if st.button("Clear Chat"):

        st.session_state.messages = []

        st.rerun()


# ==========================================
# CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# Display previous messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            for source in message.get("sources", []):

                with st.expander(
                    f"📹 {source['video_name']} | "
                    f"{source['start_time']:.1f}s - "
                    f"{source['end_time']:.1f}s"
                ):

                    st.write(source["text"])


# ==========================================
# USER INPUT
# ==========================================

question = st.chat_input(
    "Ask anything about your videos..."
)


if question:

    # Display user question

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)


    # Retrieve and generate answer

    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "Searching videos and generating answer..."
            ):

                results = retrieve_context(question)

                answer = generate_answer(
                    question,
                    results
                )

            st.markdown(answer)

            # Prepare source information

            sources = []

            for document, metadata in zip(
                results["documents"][0],
                results["metadatas"][0]
            ):

                sources.append(
                    {
                        "video_name": metadata["video_name"],
                        "start_time": metadata["start_time"],
                        "end_time": metadata["end_time"],
                        "text": document
                    }
                )

            # Display retrieved sources

            st.markdown("### 📚 Retrieved Sources")

            for index, source in enumerate(sources):

                with st.expander(
                    f"Source {index + 1}: "
                    f"{source['video_name']} "
                    f"({source['start_time']:.1f}s - "
                    f"{source['end_time']:.1f}s)"
                ):

                    st.write(source["text"])

            # Save assistant response

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                }
            )

        except Exception as error:

            st.error(
                f"Something went wrong: {error}"
            )