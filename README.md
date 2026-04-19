# 🧠 RAG Chatbot

A lightweight RAG (Retrieval-Augmented Generation) chatbot built with **Streamlit**, **FAISS**, and **Groq LLM**.

## ✨ Features

- 📄 **Multi-PDF Support** — Upload multiple documents
- 🔍 **Semantic Search** — Embeddings-based retrieval with FAISS
- 🤖 **Groq LLM** — Fast responses via Llama 3.3-70B
- 💾 **Chat Memory** — Context-aware conversations
- 🎨 **Beautiful UI** — Dark mode compatible
- 🔐 **Secure** — API keys from `.env` only

## 🚀 Quick Start

### 1. Setup Config
```powershell
Copy-Item .env.example .env
```

### 2. Add API Key
Edit `.env` and add your Groq API key:
```
GROQ_API_KEY=gsk_your_key_here
```
Get a free key at: https://console.groq.com/keys

### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 4. Run the App
```powershell
streamlit run app.py
```

The app opens at: **http://localhost:8501**

## 📖 How It Works

1. **Upload PDFs** → Text extracted and chunked (500-word pieces)
2. **Embed** → Each chunk vectorized using sentence-transformers
3. **Index** → Vectors stored in FAISS for fast retrieval
4. **Query** → Your question matched against indexed chunks
5. **Generate** → Groq LLM creates answer from top-3 chunks
6. **Cite** → AI shows which document the answer came from

## 📦 Files

| File | Purpose |
|------|---------|
| `app.py` | Streamlit UI & main app |
| `rag.py` | RAG pipeline (embedding, retrieval) |
| `requirements.txt` | Python dependencies |
| `.env` | Your Groq API key (git-ignored) |
| `.env.example` | Template (safe to commit) |

## ⚙️ Configuration

### Chunk Size
Edit `rag.py`:
```python
CHUNK_SIZE = 500       # Words per chunk
CHUNK_OVERLAP = 50     # Overlap between chunks
TOP_K = 3              # Chunks to retrieve
```

### Groq Model
Edit `app.py` (search for `model=`):
```python
model="llama-3.3-70b-versatile"  # Change as needed
```

Available models: https://console.groq.com/docs/models

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| "API key required" | Copy `.env.example` to `.env` and add your key |
| "No PDFs uploaded" | Click "Upload PDFs" in sidebar |
| Import errors | Run `pip install -r requirements.txt` |
| Slow startup | First load downloads embedding model (~100MB) |

## 📝 Usage Example

1. Click **📄 Upload PDFs** in sidebar
2. Select your PDF files
3. Type your question in the chat box
4. AI responds with answer + source citations

---

**Made with ❤️ using Streamlit + FAISS + Groq**
