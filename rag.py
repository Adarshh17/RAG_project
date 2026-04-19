import PyPDF2
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K = 3

model = SentenceTransformer("all-MiniLM-L6-v2")


def extract_text(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def chunk_text(text):
    words = text.split()
    chunks = []
    for i in range(0, len(words), CHUNK_SIZE - CHUNK_OVERLAP):
        chunk = " ".join(words[i : i + CHUNK_SIZE])
        if chunk:
            chunks.append(chunk)
    return chunks


def build_index(chunks):
    embeddings = model.encode(chunks).astype("float32")
    faiss.normalize_L2(embeddings)
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    return index, embeddings


def retrieve(query, index, chunks):
    q_emb = model.encode([query]).astype("float32")
    faiss.normalize_L2(q_emb)
    _, indices = index.search(q_emb, TOP_K)
    return [chunks[i] for i in indices[0]]