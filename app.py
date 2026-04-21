import streamlit as st
import os
from groq import Groq
from rag import extract_text, chunk_text, build_index, retrieve
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ── Page config ────────────────────────────────────────────
st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="auto",
    menu_items={"About": "RAG Chatbot with Groq + FAISS"}
)

# ── Dark mode + Enhanced styling ────────────────────────────
st.markdown("""
    <style>
    /* Chat styling */
    .stChatMessage { 
        border-radius: 12px;
        padding: 1.5rem;
    }
    
    /* Sidebar */
    .stSidebar { 
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stSidebar [data-testid="stMarkdownContainer"] {
        color: #fff;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #667eea;
    }
    
    /* Cards */
    .stCard {
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    /* Hide menu & footer */
    #MainMenu, footer { visibility: hidden; }
    
    /* Success messages */
    .stSuccess {
        border-radius: 8px;
        padding: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🧠 RAG Chatbot")
st.caption("Upload one or more PDFs and chat with them. Remembers your conversation.")

# ── Sidebar ────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Setup & Configuration")
    
    # API Key from environment variable (with manual override option)
    api_key = os.getenv("GROQ_API_KEY", "")
    if not api_key:
        api_key = st.text_input("🔑 Groq API Key (or set GROQ_API_KEY env var)", type="password", placeholder="gsk_...")
    else:
        st.success("✅ API Key loaded from environment")
    
    st.divider()
    
    # Multiple file upload with better mobile support
    st.subheader("📄 Upload Documents")
    uploaded_files = st.file_uploader(
        "Select one or more PDFs",
        type="pdf",
        accept_multiple_files=True,
        help="Upload PDFs to index and chat with. Works on mobile too!"
    )
    
    st.divider()
    
    # Chat controls
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    with col2:
        if st.button("🔄 Reset Index", use_container_width=True):
            if "indexed_files" in st.session_state:
                del st.session_state.indexed_files
            if "chunks_all" in st.session_state:
                del st.session_state.chunks_all
            if "index_all" in st.session_state:
                del st.session_state.index_all
            st.rerun()
    
    st.divider()
    
    # Info section
    with st.expander("ℹ️ How it works"):
        st.markdown("""
        **RAG Pipeline:**
        1. PDFs → chunked into 500-word pieces  
        2. Each chunk → embedded (MiniLM)  
        3. Your query → find top-3 similar chunks  
        4. Chunks + chat history → Groq LLM  
        5. Answer grounded in your documents  
        
        **Features:**
        - Multi-document support
        - Context-aware answers
        - Chat memory (last 6 messages)
        - Dark mode compatible
        """)
    
    st.divider()
    st.caption("Made with ❤️ using Streamlit + FAISS + Groq")

# ── Guards ─────────────────────────────────────────────────
if not api_key:
    st.error("❌ Groq API key required. Set GROQ_API_KEY environment variable or paste it in the sidebar.")
    st.stop()

# Initialize session state for RAG
if "all_chunks" not in st.session_state:
    st.session_state.all_chunks = []
if "index_all" not in st.session_state:
    st.session_state.index_all = None
if "all_texts" not in st.session_state:
    st.session_state.all_texts = []

# ── Index PDFs (cached per file) ────────────────────────────
@st.cache_resource(show_spinner="Indexing your PDFs…")
def load_rag_multi(file_list):
    """Load and index multiple PDFs"""
    import io
    all_chunks = []
    all_texts = []
    
    for file in file_list:
        text = extract_text(io.BytesIO(file.getvalue()))
        all_texts.append((file.name, text))
        chunks = chunk_text(text)
        all_chunks.extend([{"file": file.name, "text": chunk} for chunk in chunks])
    
    # Extract plain text chunks for embedding
    plain_chunks = [c["text"] for c in all_chunks]
    if plain_chunks:
        index, _ = build_index(plain_chunks)
    else:
        index = None
    
    return all_chunks, index, all_texts

# Process uploaded files if any
if uploaded_files:
    all_chunks, index, all_texts = load_rag_multi(uploaded_files)
    st.session_state.all_chunks = all_chunks
    st.session_state.index_all = index
    st.session_state.all_texts = all_texts
    
    # Display indexed files
    with st.expander("📊 Indexed Documents", expanded=True):
        cols = st.columns(len(uploaded_files))
        for idx, file in enumerate(uploaded_files):
            with cols[idx]:
                st.metric(file.name, f"{sum(1 for c in all_chunks if c['file'] == file.name)} chunks")
    st.divider()
else:
    if st.session_state.all_chunks:
        st.info("📄 Using previously uploaded documents. Upload new PDFs to update.")
        with st.expander("📊 Current Documents"):
            for file_name, _ in st.session_state.all_texts:
                st.write(f"✓ {file_name}")
    else:
        st.info("📄 No PDFs uploaded yet. Upload PDFs to ground answers in your documents, or chat freely without documents.")

client = Groq(api_key=api_key)

# ── Session state ──────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Render chat history ────────────────────────────────────
st.subheader("💬 Conversation")
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Chat input ─────────────────────────────────────────────
if query := st.chat_input("Ask anything about your documents…"):

    # Show user message
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    # Build context from documents if available
    context = ""
    if st.session_state.index_all and st.session_state.all_chunks:
        # Retrieve relevant chunks from indexed content
        plain_chunks = [c["text"] for c in st.session_state.all_chunks]
        context_chunks = retrieve(query, st.session_state.index_all, plain_chunks)
        
        # Add file source attribution
        context_with_sources = []
        for chunk in context_chunks:
            for doc_chunk in st.session_state.all_chunks:
                if doc_chunk["text"] == chunk:
                    context_with_sources.append(f"**From: {doc_chunk['file']}**\n{chunk}")
                    break
        
        context = "\n\n---\n\n".join(context_with_sources)

    # Build system prompt based on whether we have documents
    if context:
        system_prompt = f"""You are a helpful assistant that answers questions based on uploaded documents.
Use ONLY the context below to answer. If the answer isn't in the context, say so honestly.
Do not make things up. Always cite which document the information came from.

Document context:
{context}"""
    else:
        system_prompt = """You are a helpful AI assistant. Answer questions helpfully and accurately.
No documents have been uploaded, so provide your best knowledge."""

    groq_messages = [{"role": "system", "content": system_prompt}]

    # Inject last 6 messages as memory (3 turns)
    for m in st.session_state.messages[-6:]:
        groq_messages.append({"role": m["role"], "content": m["content"]})

    # Stream response
    with st.chat_message("assistant"):
        response_box = st.empty()
        full_response = ""

        stream = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            max_tokens=512,
            messages=groq_messages,
            stream=True,
        )

        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            full_response += delta
            response_box.markdown(full_response + "▌")

        response_box.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})