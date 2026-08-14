# 🏥 Policy & Claims Copilot

A powerful **RAG (Retrieval-Augmented Generation)** powered Streamlit application that answers insurance policy questions and performs intelligent claim pre-checks using OpenAI's language models.

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Technical Details](#technical-details)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Overview

**Policy & Claims Copilot** is an intelligent assistant that helps customers:
1. **Ask policy questions** - Get instant, grounded answers directly from insurance policy documents
2. **Pre-check claims** - Assess whether a claim is likely covered or excluded based on policy terms

The application uses a **RAG (Retrieval-Augmented Generation)** approach to ensure all answers are grounded in actual policy text, preventing hallucinations and ensuring accuracy.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   Streamlit UI Layer                         │
│  (Web Interface - Policy Q&A Chat + Claims Form)            │
└────────┬────────────────────────────────────────────────────┘
         │
         ├──► Policy Q&A Tab: Chat Interface
         │    └─► User Question → RAG Engine → Grounded Answer
         │
         └──► Claims Pre-Check Tab: Form-based Assessment
              └─► Claim Scenario → RAG Engine → Coverage Verdict

┌─────────────────────────────────────────────────────────────┐
│              RAG Engine (rag_engine.py)                      │
│  • Loads & chunks PDFs (PyMuPDF)                            │
│  • Embeds chunks (OpenAI Embeddings)                        │
│  • Stores in vector DB (ChromaDB)                           │
│  • Retrieves top-k similar chunks                           │
│  • Sends to LLM with context                                │
└────────┬────────────────────────────────────────────────────┘
         │
    ┌────┴────┐
    │          │
┌───▼──┐   ┌──▼───┐
│Vector│   │ LLM  │
│Store │   │(GPT) │
│ (DB) │   └──────┘
└──────┘

Configuration & Helpers:
  • config.py: Settings & system prompts
  • claims_checker.py: Claim scenario builder
```

---

## ✨ Features

### 1. **Policy Q&A Chat Interface**
- Ask natural language questions about any insurance policy
- Get answers grounded in exact policy text
- View source citations with page numbers
- Context-aware retrieval using vector embeddings

### 2. **Claims Pre-Check Assessment**
- Fill in claim details (diagnosis, treatment, hospital type, etc.)
- Get a clear verdict: LIKELY COVERED | LIKELY EXCLUDED | UNCLEAR
- View relevant policy clauses used in assessment
- Understand key considerations (waiting periods, sub-limits, co-pays)

### 3. **Multi-PDF Support**
- Upload multiple policy documents at once
- Unified search across all documents
- Track which policy clause is the source

### 4. **Session Management**
- Chat history persistence within session
- Clear chat or reset everything with one click
- Model selection (gpt-4o-mini, gpt-4o, gpt-3.5-turbo)

---

## 📦 Prerequisites

- **Python 3.9+**
- **OpenAI API Key** (with sufficient quota)
- **~500 MB disk space** (for ChromaDB and embeddings)
- **Internet connection**

---

## 🚀 Installation

### Step 1: Clone/Download the Project
```bash
cd policy_claim_copilot
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-actual-key-here
```

---

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# LLM Settings
DEFAULT_LLM_MODEL = "gpt-4o-mini"      # or "gpt-4o", "gpt-3.5-turbo"
EMBEDDING_MODEL   = "text-embedding-3-small"

# RAG Settings
CHUNK_SIZE      = 800         # Characters per chunk
CHUNK_OVERLAP   = 150         # Overlap between chunks
TOP_K_RETRIEVAL = 6           # Top K chunks to retrieve

# Vector Store
CHROMA_DB_PATH  = "./chroma_db"
COLLECTION_NAME = "policy_documents"

# Sample Policy
SAMPLE_POLICY_DIR  = "./sample_policies"
SAMPLE_POLICY_NAME = "HealthShield_Plus_Policy.pdf"
```

---

## 💻 Usage

### Option 1: Run Using Batch Script (Windows)
```bash
.\run.bat
```

### Option 2: Run Using Shell Script (Mac/Linux)
```bash
bash run.sh
```

### Option 3: Run Directly
```bash
streamlit run app.py
```

The app will open at: **http://localhost:8501**

### Workflow:

1. **Enter OpenAI API Key** in the sidebar (left panel)
2. **Choose a Model** (gpt-4o-mini is fastest & cheapest)
3. **Upload a Policy PDF** or click "Load Sample Policy"
4. **Click "Index PDFs"** to process the document
5. **Wait for success message** "Policy indexed and ready!"
6. **Start using:**
   - **Tab 1 (Policy Q&A):** Type questions about the policy
   - **Tab 2 (Claims Pre-Check):** Fill the form and assess a claim

---

## 📂 Project Structure

```
policy_claim_copilot/
├── app.py                 # Main Streamlit application
├── config.py              # Configuration & system prompts
├── rag_engine.py          # RAG pipeline core logic
├── claims_checker.py      # Claim scenario builder & verdict extractor
├── requirements.txt       # Python dependencies
├── .env.example           # Environment template
├── .env                   # Your actual API key (DO NOT COMMIT)
├── run.bat                # Windows batch runner
├── run.sh                 # Unix shell runner
├── README.md              # This file
├── chroma_db/             # Vector database (auto-created)
├── sample_policies/       # Sample PDFs (auto-created)
└── SBI_GeneralHealth.pdf  # Example health policy PDF
```

---

## 🔧 How It Works

### Phase 1: PDF Indexing (One-Time Setup)

```
User Upload PDF
    ↓
[rag_engine.load_and_index()]
    ├─ Load PDF pages using PyMuPDF
    │  └─ Each page → Document object with metadata
    │
    ├─ Split into chunks (RecursiveCharacterTextSplitter)
    │  └─ 800 characters per chunk, 150-char overlap
    │
    ├─ Generate embeddings (OpenAI text-embedding-3-small)
    │  └─ Each chunk → 1536-dimensional vector
    │
    └─ Store in ChromaDB (vector database)
       └─ Searchable by semantic similarity
```

### Phase 2: Query Processing (Per Question/Claim)

```
User Question / Claim Scenario
    ↓
[rag_engine.query()]
    ├─ Embed the question using same model
    │  └─ Question → 1536-dimensional vector
    │
    ├─ Retrieve top-K similar chunks from ChromaDB
    │  └─ Cosine similarity search → Top 6 chunks
    │
    ├─ Build prompt with context
    │  └─ System Prompt + Policy Context + Question
    │
    ├─ Send to OpenAI LLM (ChatGPT)
    │  └─ Streaming response generation
    │
    └─ Return: Answer + Source Citations
       └─ Format: [Page X - Section Y]
```

---

## 🧠 Technical Details

### Code Structure

#### **config.py** (Configuration Hub)
```python
# Stores all configurable parameters:
- LLM model names & versions
- RAG hyperparameters (chunk size, retrieval count)
- Vector store paths
- System prompts for Q&A & Claims
```

#### **rag_engine.py** (RAG Core)
```python
class PolicyRAGEngine:
    def __init__(api_key, model)
        # Initialize with API key and model selection
    
    def initialize()
        # Set up embeddings & LLM
    
    def load_and_index(pdf_paths)
        # Load PDFs → Split → Embed → Store in ChromaDB
        # Returns: {total_pages, total_chunks}
    
    def query(question, mode="qa"|"claims")
        # Retrieve context → Build prompt → Call LLM
        # Returns: {answer, sources, mode}
    
    def is_ready()
        # Check if engine is initialized & has documents
```

#### **claims_checker.py** (Claims Logic)
```python
def build_claim_scenario(claim_data)
    # Convert form fields into structured text for LLM
    # Input: {diagnosis, treatment, hospital_type, ...}
    # Output: Formatted claim scenario string

def precheck_claim(rag_engine, claim_data)
    # Build scenario → Query RAG engine in "claims" mode
    # Returns: {answer, sources, scenario}

def extract_verdict(answer)
    # Parse LLM response for verdict keywords
    # Returns: "covered" | "excluded" | "unclear" | "unknown"
```

#### **app.py** (Streamlit UI)
```python
# Session State Management
- Persistent engine across page reruns
- Chat history accumulation

# Sidebar Controls
- API key input (with env var fallback)
- Model selection dropdown
- PDF upload & indexing
- Sample policy loader
- Session reset buttons

# Main Tabs
1. Policy Q&A
   - Chat message display with sources
   - Chat input → Query → Display answer & citations

2. Claims Pre-Check
   - Form with diagnosis, treatment, hospital type, etc.
   - Submit → Process → Display verdict & relevant clauses
```

### Data Flow Example

**Question:** "What amount is covered for cataract surgery?"

```
1. User types question in chat input
2. Streamlit adds to session_state.chat
3. Call engine.query(question, mode="qa")
4. RAG Engine:
   a) Embed question
   b) Search ChromaDB → Get 6 most similar chunks
   c) Build prompt with these chunks as context
   d) Call GPT-4o-mini API with prompt
   e) Collect sources (page numbers, sections)
5. Display answer + collapsible source citations
```

---

## 🐛 Troubleshooting

### Issue: "Invalid API Key"
**Solution:** 
- Check `.env` file has correct OpenAI API key
- Ensure key starts with `sk-`
- Visit https://platform.openai.com/account/api-keys to verify

### Issue: "No documents indexed yet"
**Solution:**
- Upload a PDF in the sidebar
- Click "Index PDFs" button
- Wait for success message

### Issue: Slow indexing
**Solution:**
- Reduce `CHUNK_SIZE` in `config.py` (currently 800)
- This creates more chunks but indexes faster
- Trade-off: Smaller context per retrieval

### Issue: Low quality answers
**Solution:**
- Try `gpt-4o` instead of `gpt-4o-mini` (better but slower)
- Increase `TOP_K_RETRIEVAL` in `config.py` (e.g., 8 or 10)
- Ensure policy PDF is high quality (searchable text, not images)

### Issue: ChromaDB errors
**Solution:**
- Delete `chroma_db/` folder
- Re-index your PDFs
- This clears corrupted vector store

### Issue: Out of memory
**Solution:**
- Close other applications
- Reduce `TOP_K_RETRIEVAL` (default 6)
- Use smaller PDFs for testing

---

## 📊 Performance & Costs

### Time Estimates
- **PDF Indexing:** 10-30 seconds per 100 pages
- **Query Response:** 3-8 seconds (network latency + LLM)
- **Verdict Generation:** 5-10 seconds

### OpenAI API Costs (Approximate)
- **Embeddings:** $0.02 per 1M tokens (~$2-3 per 500-page document)
- **Queries (gpt-4o-mini):** $0.15 per 1M input + $0.60 per 1M output tokens
- **Typical query:** $0.001-0.005 per question

---

## 🔐 Security Notes

- **Never commit `.env` file** to version control
- **Use environment variables** for API keys in production
- **Rate limit API calls** in production to prevent abuse
- **Validate file uploads** to prevent arbitrary code execution

---

## 📚 Example Prompts

### Policy Q&A Examples:
```
• "What is the maximum coverage for cataract surgery?"
• "How many days of hospitalization are covered?"
• "What is the waiting period for pre-existing conditions?"
• "Are ambulance charges covered?"
• "What is the co-payment percentage?"
```

### Claims Pre-Check Examples:
```
Diagnosis: Cataract
Treatment: Cataract Surgery
Hospital: Network Hospital (Cashless)
Hospitalization: Planned
Policy Start: 01-Jan-2023
Claim Amount: 85,000
```

---

## 🚀 Advanced Usage

### Custom System Prompts
Edit `SYSTEM_PROMPT_QA` or `SYSTEM_PROMPT_CLAIMS` in `config.py` to customize LLM behavior.

### Different Embedding Models
Change `EMBEDDING_MODEL` in `config.py`:
- `text-embedding-3-small` (cheap, 1536 dims)
- `text-embedding-3-large` (expensive, 3072 dims)

### Persistent Vector Store
By default, ChromaDB stores vectors in `./chroma_db/`. To use an existing database:
```python
# Just run the app again — it auto-loads existing vectors
```

---

## 🤝 Contributing

To extend this project:
1. Add new modes in `rag_engine.query()` (e.g., "summary", "benefits_list")
2. Customize system prompts in `config.py`
3. Add PDF preprocessing in `load_and_index()` (e.g., page splitting)
4. Enhance UI with Streamlit components

---

## 📞 Support & Feedback

For issues or suggestions:
1. Check the **Troubleshooting** section
2. Review OpenAI API documentation
3. Verify PDF quality (must be searchable text)

---

## 📄 License

This project is for educational purposes.

---

## 🎓 Learning Resources

- **LangChain Documentation:** https://python.langchain.com/
- **Streamlit Docs:** https://docs.streamlit.io/
- **ChromaDB Guide:** https://docs.trychroma.com/
- **OpenAI API:** https://platform.openai.com/docs/

---

**Last Updated:** August 2024  
**Version:** 1.0  
**Status:** Production Ready
