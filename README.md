# 🎥 Video RAG Assistant

### AI-Powered Video Question Answering Using Retrieval-Augmented Generation (RAG)

An AI-powered Video RAG Assistant that allows users to ask natural-language questions about video content and receive context-aware answers with relevant video references and timestamps.

Built using Python, OpenAI Whisper, BGE-M3, ChromaDB, Ollama, Qwen3, and Streamlit.

---

## 🚀 Project Overview

Finding specific information in long videos can be time-consuming.

The Video RAG Assistant addresses this problem by converting video content into searchable text and using Retrieval-Augmented Generation (RAG) to answer questions based on the retrieved information.

Users can upload and process video content through the project's processing pipeline, ask questions about the processed videos, and receive relevant answers in English along with source video names and timestamps.

The current implementation supports Hindi speech content and translates it into English during transcription.

## ✨ Key Features

- 🎬 Video-to-audio conversion using FFmpeg.
- 🎙️ Hindi speech transcription and English translation using OpenAI Whisper.
- ✂️ Transcript chunking with 30-second chunks and 5-second overlap.
- 🧠 Semantic embedding generation using BGE-M3.
- 🗄️ Persistent vector storage using ChromaDB.
- 🔍 Semantic similarity search for relevant transcript retrieval.
- 🤖 Context-aware answer generation using Qwen3 4B Instruct.
- ⏱️ Source video names and timestamps for retrieved information.
- 💬 Interactive chatbot interface using Streamlit.
- 🖥️ Local model execution using Ollama.

## 🖥️ Application Preview

![Video RAG Assistant](screenshots/app-screenshot.png)

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FFmpeg | Video-to-audio conversion |
| OpenAI Whisper | Speech recognition and translation |
| Ollama | Local LLM and embedding model execution |
| BGE-M3 | Text embedding generation |
| ChromaDB | Vector database |
| Qwen3 4B Instruct | Answer generation |
| Streamlit | Interactive web interface |
| NumPy | Embedding data handling |

## 🏗️ System Architecture

```text
              Input Videos
                   |
                   v
            FFmpeg Conversion
               MP4 → MP3
                   |
                   v
             OpenAI Whisper
        Hindi Speech → English Text
                   |
                   v
           Transcript Chunking
        30-second chunks, 5-sec overlap
                   |
                   v
            BGE-M3 Embeddings
                   |
                   v
               ChromaDB
             Vector Storage
                   |
                   |
              User Question
                   |
                   v
             Query Embedding
                   |
                   v
        Semantic Similarity Search
                   |
                   v
          Retrieve Relevant Chunks
                   |
                   v
           Qwen3 4B Instruct
                   |
                   v
          Context-Aware Answer
                   |
                   v
       Answer + Video References
              + Timestamps
```

## 📂 Project Structure

```text
video-rag-assistant/
│
├── app.py
├── process_videos.py
├── transcribe_audio.py
├── chunk_transcripts.py
├── test_embedding.py
├── generate_embeddings.py
├── store_embeddings.py
├── semantic_search.py
├── rag_chat.py
│
├── screenshots/
├── assets/
│   └── course-certificate.webp
│
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

Generated data folders are created locally during execution and are excluded from Git version control.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/video-rag-assistant.git

cd video-rag-assistant
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Install FFmpeg

Install FFmpeg and add it to your system PATH.

Verify the installation:

```bash
ffmpeg -version
```

### 5. Install Ollama

Download and install Ollama:

https://ollama.com/

Download the required models:

```bash
ollama pull bge-m3

ollama pull qwen3:4b-instruct
```

Ensure Ollama is running before executing the application.

## ▶️ How to Run the Project

### Step 1: Add Video Files

Create a `videos` folder in the project directory and place your video files inside it.

### Step 2: Convert Videos into Audio

```bash
python process_videos.py
```

This converts the input MP4 files into MP3 audio files using FFmpeg.

### Step 3: Transcribe and Translate Audio

```bash
python transcribe_audio.py
```

OpenAI Whisper processes the audio, recognizes Hindi speech, and translates it into English text while preserving timestamp information.

### Step 4: Generate Transcript Chunks

```bash
python chunk_transcripts.py
```

The transcript is divided into 30-second chunks with a 5-second overlap to preserve contextual continuity.

### Step 5: Generate Embeddings

```bash
python generate_embeddings.py
```

BGE-M3 converts transcript chunks into numerical vector representations for semantic search.

### Step 6: Store Embeddings in ChromaDB

```bash
python store_embeddings.py
```

The generated embeddings and associated metadata are stored in a persistent ChromaDB collection.

### Step 7: Launch the Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to interact with the Video RAG Assistant.

## 🧪 Testing

The application was tested with different types of questions, including:

- Factual questions about video content.
- Conceptual and reasoning-based questions.
- Summarization of video content.
- Retrieval of relevant video names and timestamps.
- Questions about topics not covered in the available videos.

The application uses retrieved transcript context to generate answers and is designed to reduce unsupported or irrelevant responses.

## 🔮 Future Improvements

- Direct video playback from retrieved timestamps.
- Support for additional languages.
- Improved retrieval accuracy using reranking techniques.
- Support for larger video collections.
- Retrieval and answer quality evaluation.
- Deployment with remotely accessible model inference.

## ⚠️ Limitations

- Video processing and inference currently run locally.
- Ollama must be installed and running.
- Processing time depends on video duration and available hardware.
- Answer quality depends on transcript accuracy and retrieval relevance.
- The project currently uses a local ChromaDB database.

## 🎓 Course Acknowledgement

This project was developed as part of the **The Ultimate Job Ready Data Science Course**, an online course authorized by **CodeWithHarry** and offered through codewithharry.com.

The course provided an opportunity to learn and apply practical Data Science and AI concepts through hands-on implementation.

### Course Completion Certificate

![The Ultimate Job Ready Data Science Course Certificate](assets/course-certificate.webp)

**Certificate Awarded To:** Prajyot Vishal Wadewale

**Completion Date:** 30 December 2026

**Instructor:** Harry, CodeWithHarry

## 👨‍💻 Author

**Prajyot Wadewale**

B.Tech Computer Science and Engineering

- GitHub: https://github.com/prajyotwadewale
- LinkedIn: www.linkedin.com/in/prajyotwadewale

---

⭐ If you find this project useful, consider giving it a star!