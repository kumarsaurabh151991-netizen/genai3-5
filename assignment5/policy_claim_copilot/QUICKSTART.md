# 🚀 Quick Start Guide

## Prerequisites
- Python 3.9+
- OpenAI API Key with sufficient quota (see: https://platform.openai.com/account/api-keys)
- ~500 MB disk space
- Internet connection

---

## 🎯 30-Second Setup

### Windows:
```powershell
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API key
copy .env.example .env
# Edit .env and add your OpenAI API key: OPENAI_API_KEY=sk-your-key

# 3. Run the app
.\run.bat
```

### Mac/Linux:
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API key
cp .env.example .env
# Edit .env and add your OpenAI API key: OPENAI_API_KEY=sk-your-key

# 3. Run the app
bash run.sh
```

### Direct Command (All Platforms):
```bash
streamlit run app.py
```

✅ **App will open at:** http://localhost:8501

---

## 📊 Generating the PowerPoint Presentation

The presentation explains the code architecture with deep technical understanding.

### Option 1: Auto-Generate (Recommended)
```bash
# Install python-pptx
pip install python-pptx

# Generate presentation
python generate_presentation.py
```

Output: `Policy_Claims_Copilot_Presentation.pptx`

### Option 2: Manual Generation
If the above doesn't work, run in Python:
```python
from generate_presentation import create_presentation
create_presentation()
```

---

## 📖 Documentation Files

| File | Purpose |
|------|---------|
| **README.md** | Full documentation with architecture, code structure, troubleshooting |
| **QUICKSTART.md** | This file - fast setup instructions |
| **generate_presentation.py** | Creates PowerPoint with 21 slides on code architecture |
| **Policy_Claims_Copilot_Presentation.pptx** | Generated presentation (after running generate_presentation.py) |

---

## 💡 First Steps After Installation

1. **Upload a Policy PDF:**
   - Prepare a health insurance policy PDF (must be searchable text)
   - Or use "Load Sample Policy" button

2. **Index the PDF:**
   - Click "Index PDFs" in sidebar
   - Wait for "Policy indexed and ready!" message

3. **Try Policy Q&A:**
   - Example: "What amount is covered for cataract surgery?"
   - Answer will include page citations

4. **Try Claims Pre-Check:**
   - Fill in claim details (diagnosis, treatment, etc.)
   - Get verdict: LIKELY COVERED / LIKELY EXCLUDED / UNCLEAR

---

## 🔧 Configuration

Edit `config.py` to customize:

```python
# LLM Settings (default: gpt-4o-mini for speed/cost)
DEFAULT_LLM_MODEL = "gpt-4o-mini"  # or "gpt-4o", "gpt-3.5-turbo"

# RAG Settings
CHUNK_SIZE = 800        # Smaller = more chunks, slower indexing
TOP_K_RETRIEVAL = 6     # Larger = slower queries, better context

# Storage
CHROMA_DB_PATH = "./chroma_db"
```

---

## 📁 Project Structure

```
policy_claim_copilot/
├── app.py                          # Main Streamlit app (UI)
├── config.py                       # Configuration & system prompts
├── rag_engine.py                   # RAG core (PDF indexing + querying)
├── claims_checker.py               # Claims assessment logic
├── generate_presentation.py        # PowerPoint generator
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment template
├── .env                            # Your API key (DO NOT COMMIT)
├── run.bat                         # Windows launcher
├── run.sh                          # Unix launcher
├── README.md                       # Full documentation
├── QUICKSTART.md                   # This file
├── chroma_db/                      # Vector database (auto-created)
├── sample_policies/                # Sample PDFs (auto-created)
└── Policy_Claims_Copilot_Presentation.pptx  # Generated presentation
```

---

## 🐛 Common Issues & Solutions

### "Invalid API Key"
```
❌ Fix: Check .env has correct OPENAI_API_KEY=sk-xxx
❌ Fix: Ensure key has sufficient quota
❌ Fix: Visit https://platform.openai.com/account/api-keys
```

### "No documents indexed yet"
```
❌ Fix: Upload PDF in sidebar
❌ Fix: Click "Index PDFs" button
❌ Fix: Wait for success message
```

### "ModuleNotFoundError: No module named 'streamlit'"
```
❌ Fix: pip install -r requirements.txt
```

### "ModuleNotFoundError: No module named 'pptx'"
```
❌ Fix: pip install python-pptx
```

### Slow indexing / Queries
```
✓ Reduce CHUNK_SIZE in config.py (default 800)
✓ Reduce TOP_K_RETRIEVAL (default 6)
✓ Use gpt-4o-mini instead of gpt-4o
```

---

## 💰 Cost Estimates (OpenAI API)

| Operation | Cost | Time |
|-----------|------|------|
| Index 500-page PDF | ~$2-3 | 10-30 sec |
| Per query (gpt-4o-mini) | $0.001-0.005 | 3-8 sec |
| Per query (gpt-4o) | $0.01-0.05 | 5-15 sec |

---

## 🎓 Learning & Customization

### Modify System Prompts
Edit `config.py`:
```python
SYSTEM_PROMPT_QA = """You are a Policy & Claims Copilot assistant.
Answer questions about insurance policies using ONLY the policy context provided.
..."""
```

### Add New Features
1. Extend `rag_engine.query()` with new modes
2. Add form fields to `app.py`
3. Create new processing functions in `claims_checker.py`

### Different Embedding Models
```python
EMBEDDING_MODEL = "text-embedding-3-large"  # Larger, more expensive
```

---

## 📞 Support Resources

- **LangChain Docs:** https://python.langchain.com/
- **Streamlit Docs:** https://docs.streamlit.io/
- **ChromaDB Docs:** https://docs.trychroma.com/
- **OpenAI API:** https://platform.openai.com/docs/

---

## 🎉 You're Ready!

```
✓ Python installed
✓ Dependencies: pip install -r requirements.txt
✓ API Key: Added to .env
✓ Run: streamlit run app.py
✓ Generate Presentation: python generate_presentation.py

🚀 Start using Policy & Claims Copilot!
```

**Last Updated:** August 2024  
**Version:** 1.0  
**Status:** Production Ready ✅
