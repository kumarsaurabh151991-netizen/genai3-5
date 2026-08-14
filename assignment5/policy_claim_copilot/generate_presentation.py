"""
generate_presentation.py - Create a PowerPoint presentation for Policy & Claims Copilot

This script generates a comprehensive presentation with code-level understanding
of the Policy & Claims Copilot application.

Run: python generate_presentation.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor


def create_presentation():
    """Create a comprehensive PowerPoint presentation."""
    
    # Create presentation object
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define color scheme
    DARK_BLUE = RGBColor(31, 78, 121)
    LIGHT_BLUE = RGBColor(79, 129, 189)
    ACCENT_ORANGE = RGBColor(242, 142, 44)
    WHITE = RGBColor(255, 255, 255)
    BLACK = RGBColor(0, 0, 0)
    
    def add_title_slide(title, subtitle):
        """Add a title slide."""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = DARK_BLUE
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        title_p = title_frame.paragraphs[0]
        title_p.text = title
        title_p.font.size = Pt(54)
        title_p.font.bold = True
        title_p.font.color.rgb = WHITE
        title_p.alignment = PP_ALIGN.CENTER
        
        # Add subtitle
        subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(2))
        subtitle_frame = subtitle_box.text_frame
        subtitle_frame.word_wrap = True
        subtitle_p = subtitle_frame.paragraphs[0]
        subtitle_p.text = subtitle
        subtitle_p.font.size = Pt(24)
        subtitle_p.font.color.rgb = LIGHT_BLUE
        subtitle_p.alignment = PP_ALIGN.CENTER
    
    def add_content_slide(title, content_list):
        """Add a content slide with bullet points."""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = WHITE
        
        # Add title with blue bar
        title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
        title_shape.fill.solid()
        title_shape.fill.fore_color.rgb = DARK_BLUE
        title_shape.line.color.rgb = DARK_BLUE
        
        title_frame = title_shape.text_frame
        title_frame.text = title
        title_p = title_frame.paragraphs[0]
        title_p.font.size = Pt(40)
        title_p.font.bold = True
        title_p.font.color.rgb = WHITE
        title_p.alignment = PP_ALIGN.LEFT
        title_frame.margin_left = Inches(0.3)
        
        # Add content
        content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
        text_frame = content_box.text_frame
        text_frame.word_wrap = True
        
        for i, item in enumerate(content_list):
            if i > 0:
                text_frame.add_paragraph()
            p = text_frame.paragraphs[i]
            p.text = item
            p.level = 0
            p.font.size = Pt(18)
            p.font.color.rgb = BLACK
            p.space_before = Pt(6)
            p.space_after = Pt(6)
    
    def add_code_slide(title, code_text):
        """Add a slide with code content."""
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = WHITE
        
        # Add title
        title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
        title_shape.fill.solid()
        title_shape.fill.fore_color.rgb = DARK_BLUE
        title_shape.line.color.rgb = DARK_BLUE
        
        title_frame = title_shape.text_frame
        title_frame.text = title
        title_p = title_frame.paragraphs[0]
        title_p.font.size = Pt(40)
        title_p.font.bold = True
        title_p.font.color.rgb = WHITE
        title_p.alignment = PP_ALIGN.LEFT
        title_frame.margin_left = Inches(0.3)
        
        # Add code box
        code_box = slide.shapes.add_textbox(Inches(0.3), Inches(1.1), Inches(9.4), Inches(6))
        code_frame = code_box.text_frame
        code_frame.word_wrap = True
        code_p = code_frame.paragraphs[0]
        code_p.text = code_text
        code_p.font.name = 'Courier New'
        code_p.font.size = Pt(11)
        code_p.font.color.rgb = BLACK
    
    # ============= SLIDE 1: Title Slide =============
    add_title_slide(
        "🏥 Policy & Claims Copilot",
        "RAG-Powered Insurance Assistant\nCode-Level Deep Dive"
    )
    
    # ============= SLIDE 2: Overview =============
    add_content_slide("Overview", [
        "• Problem: Customers struggle to find answers in complex insurance policies",
        "• Solution: AI-powered assistant using Retrieval-Augmented Generation (RAG)",
        "• Two Main Features:",
        "  - Policy Q&A Chat: Ask questions, get grounded answers with citations",
        "  - Claims Pre-Check: Assess if a claim is covered before submission",
        "• Tech Stack: Python, Streamlit, LangChain, OpenAI, ChromaDB"
    ])
    
    # ============= SLIDE 3: Architecture Overview =============
    add_content_slide("Architecture Overview", [
        "┌─────────────────────────────────────┐",
        "│     Streamlit Web UI (app.py)        │",
        "│  Policy Q&A Tab | Claims Pre-Check   │",
        "└──────────────┬──────────────────────┘",
        "               │",
        "┌──────────────▼──────────────────────┐",
        "│    RAG Engine (rag_engine.py)       │",
        "│  PDF Loading → Chunking → Embedding │",
        "└──────────────┬──────────────────────┘",
        "       │               │",
        "    Vector DB      LLM (GPT)",
        "   (ChromaDB)    (OpenAI API)"
    ])
    
    # ============= SLIDE 4: How RAG Works - Part 1 =============
    add_content_slide("RAG Pipeline: Indexing Phase", [
        "Step 1: Load PDF Pages",
        "  • Use PyMuPDFLoader to extract text & metadata from PDFs",
        "  • Each page → Document object with source filename",
        "",
        "Step 2: Split into Chunks",
        "  • RecursiveCharacterTextSplitter: 800 characters per chunk",
        "  • 150-character overlap to preserve context",
        "",
        "Step 3: Generate Embeddings",
        "  • OpenAI text-embedding-3-small: 1536-dimensional vectors",
        "  • Each chunk → semantic vector representation"
    ])
    
    # ============= SLIDE 5: How RAG Works - Part 2 =============
    add_content_slide("RAG Pipeline: Storage & Retrieval", [
        "Step 3 (cont): Store in Vector Database",
        "  • ChromaDB stores embeddings with metadata (page, source)",
        "  • Enables fast semantic similarity search",
        "",
        "Step 4: Query Processing",
        "  • User question → Embed using same model (1536-dim vector)",
        "  • Search ChromaDB for top-K similar chunks (K=6 default)",
        "  • Retrieve 6 most relevant chunks from policy",
        "",
        "Step 5: LLM Generation",
        "  • Build prompt: System Prompt + Context Chunks + Question",
        "  • Send to ChatGPT → Get grounded answer with sources"
    ])
    
    # ============= SLIDE 6: Code Structure - config.py =============
    add_code_slide("config.py - Configuration Hub", """DEFAULT_LLM_MODEL = "gpt-4o-mini"
EMBEDDING_MODEL = "text-embedding-3-small"

# RAG Hyperparameters
CHUNK_SIZE = 800          # Characters per chunk
CHUNK_OVERLAP = 150       # Overlap between chunks
TOP_K_RETRIEVAL = 6       # Top K chunks to retrieve

# Vector Store
CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "policy_documents"

# System prompts for Q&A and Claims
SYSTEM_PROMPT_QA = "You are a Policy Assistant..."
SYSTEM_PROMPT_CLAIMS = "You are a Claims Pre-Assessor..."
""")
    
    # ============= SLIDE 7: Code Structure - rag_engine.py Part 1 =============
    add_code_slide("rag_engine.py - PolicyRAGEngine Class", """class PolicyRAGEngine:
    def __init__(self, api_key, model=None):
        self.api_key = api_key
        self.model = model or config.DEFAULT_LLM_MODEL
        self.embeddings = None
        self.vector_store = None
        self.llm = None
    
    def initialize(self):
        # Set up OpenAI embeddings and LLM
        self.embeddings = OpenAIEmbeddings(
            model=config.EMBEDDING_MODEL
        )
        self.llm = ChatOpenAI(model=self.model, temperature=0)
""")
    
    # ============= SLIDE 8: Code Structure - rag_engine.py Part 2 =============
    add_code_slide("rag_engine.py - load_and_index()", """def load_and_index(self, pdf_paths):
    # Step 1: Load all PDF pages
    all_docs = []
    for pdf_path in pdf_paths:
        pages = PyMuPDFLoader(pdf_path).load()
        for page in pages:
            page.metadata["source_file"] = Path(pdf_path).name
        all_docs.extend(pages)
    
    # Step 2: Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP
    )
    chunks = splitter.split_documents(all_docs)
    
    # Step 3: Embed and store in ChromaDB
    self.vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=self.embeddings,
        persist_directory=config.CHROMA_DB_PATH
    )
    return {"total_pages": len(all_docs), "total_chunks": len(chunks)}
""")
    
    # ============= SLIDE 9: Code Structure - rag_engine.py Part 3 =============
    add_code_slide("rag_engine.py - query()", """def query(self, question, mode="qa"):
    # Step 4a: Retrieve top-K chunks from vector store
    docs = self.vector_store.as_retriever(
        search_kwargs={"k": config.TOP_K_RETRIEVAL}
    ).invoke(question)  # Semantic similarity search
    
    # Step 4b: Build context with source labels
    context = ""
    for i, doc in enumerate(docs):
        page_num = doc.metadata.get("page", 0) + 1
        source_file = doc.metadata.get("source_file", "Policy")
        context += f"[Source {i+1} | {source_file} | Page {page_num}]\\n"
        context += f"{doc.page_content}\\n\\n---\\n\\n"
    
    # Step 4c: Call LLM with context
    prompt = ChatPromptTemplate.from_messages([
        ("system", config.SYSTEM_PROMPT_QA),
        ("human", f"CONTEXT:\\n{context}\\n\\nQUESTION:\\n{question}")
    ])
    answer = (prompt | self.llm | StrOutputParser()).invoke({...})
    return {"answer": answer, "sources": sources}
""")
    
    # ============= SLIDE 10: Code Structure - claims_checker.py =============
    add_code_slide("claims_checker.py - Claim Assessment", """def build_claim_scenario(claim_data):
    # Convert form inputs into structured text
    lines = ["CLAIM PRE-CHECK REQUEST", "=" * 40]
    fields = [
        ("diagnosis", "Diagnosis / Condition"),
        ("treatment", "Treatment / Procedure"),
        ("hospital_type", "Hospital Type"),
        ("hospitalization", "Hospitalization Type"),
        ("claim_amount", "Estimated Claim Amount"),
    ]
    for key, label in fields:
        value = str(claim_data.get(key, "")).strip()
        if value:
            lines.append(f"{label}: {value}")
    return "\\n".join(lines)

def precheck_claim(rag_engine, claim_data):
    scenario = build_claim_scenario(claim_data)
    result = rag_engine.query(scenario, mode="claims")
    result["scenario"] = scenario
    return result
""")
    
    # ============= SLIDE 11: Code Structure - app.py Part 1 =============
    add_code_slide("app.py - Session State & Sidebar Setup", """import streamlit as st
from rag_engine import PolicyRAGEngine
from claims_checker import precheck_claim

# Session State (persists across page reruns)
if "engine" not in st.session_state:
    st.session_state.engine = None
if "chat" not in st.session_state:
    st.session_state.chat = []

# Sidebar Configuration
with st.sidebar:
    st.title("Policy & Claims Copilot")
    api_key = st.text_input(
        "OpenAI API Key", 
        type="password",
        value=os.getenv("OPENAI_API_KEY", "")
    )
    model = st.selectbox("Model", 
        ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"])
    uploaded_files = st.file_uploader("Upload Policy PDF(s)", 
        type=["pdf"], accept_multiple_files=True)
""")
    
    # ============= SLIDE 12: Code Structure - app.py Part 2 =============
    add_code_slide("app.py - Policy Q&A Tab Logic", """with tab_qa:
    st.write("Ask questions about the policy")
    
    # Display chat history
    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("sources"):
                with st.expander(f"View {len(msg['sources'])} sources"):
                    for src in msg["sources"]:
                        st.markdown(
                            f"**{src['file']} | Page {src['page']}**"
                        )
                        st.caption(src["content"][:400])
    
    # Chat input
    question = st.chat_input("Ask about policy...")
    if question:
        st.session_state.chat.append(
            {"role": "user", "content": question}
        )
        result = engine.query(question, mode="qa")
        st.session_state.chat.append(
            {"role": "assistant", "content": result["answer"], 
             "sources": result["sources"]}
        )
        st.rerun()
""")
    
    # ============= SLIDE 13: Code Structure - app.py Part 3 =============
    add_code_slide("app.py - Claims Pre-Check Tab Logic", """with tab_claims:
    st.write("Assess if a claim is covered")
    
    with st.form("claim_form"):
        diagnosis = st.text_input("Diagnosis", 
            placeholder="e.g. Cataract")
        treatment = st.text_input("Treatment", 
            placeholder="e.g. Surgery")
        hospital_type = st.selectbox("Hospital Type", 
            ["Network", "Non-Network"])
        claim_amount = st.text_input("Claim Amount", 
            placeholder="e.g. 85000")
        submitted = st.form_submit_button("Run Pre-Check")
    
    if submitted:
        claim_data = {
            "diagnosis": diagnosis,
            "treatment": treatment,
            "hospital_type": hospital_type,
            "claim_amount": claim_amount,
        }
        result = precheck_claim(engine, claim_data)
        verdict = extract_verdict(result["answer"])
        st.subheader(f"Verdict: {verdict.upper()}")
        st.markdown(result["answer"])
""")
    
    # ============= SLIDE 14: Data Flow Example =============
    add_content_slide("Data Flow Example: User Query", [
        "User Types: 'What amount is covered for cataract surgery?'",
        "",
        "1. Streamlit captures input → add to session_state.chat",
        "2. Call: engine.query(question, mode='qa')",
        "3. RAG Engine:",
        "   a) Embed question → 1536-dim vector",
        "   b) ChromaDB search → Get 6 most similar chunks",
        "   c) Build prompt with chunks as context",
        "   d) Call OpenAI API → Get response",
        "4. Extract source info (file, page, section)",
        "5. Display answer + collapsible source citations",
        "6. Rerun page to update UI"
    ])
    
    # ============= SLIDE 15: Installation & Setup =============
    add_content_slide("Installation & Setup", [
        "Step 1: Install Python 3.9+",
        "  python --version",
        "",
        "Step 2: Install dependencies",
        "  pip install -r requirements.txt",
        "",
        "Step 3: Set environment variables",
        "  cp .env.example .env",
        "  # Edit .env and add your OpenAI API key",
        "  OPENAI_API_KEY=sk-your-key-here",
        "",
        "Step 4: Run the application",
        "  streamlit run app.py"
    ])
    
    # ============= SLIDE 16: Configuration & Tuning =============
    add_content_slide("Configuration Tuning Guide", [
        "Performance Optimization:",
        "  • CHUNK_SIZE (800): Smaller = more chunks, slower indexing",
        "  • TOP_K_RETRIEVAL (6): Larger = slower queries, better context",
        "  • EMBEDDING_MODEL: text-embedding-3-small vs large",
        "",
        "Model Selection:",
        "  • gpt-4o-mini: Fast & cheap (RECOMMENDED)",
        "  • gpt-4o: Slower but higher quality",
        "  • gpt-3.5-turbo: Cheapest but lower quality",
        "",
        "Cost Estimates:",
        "  • Embedding: ~$2-3 per 500-page document",
        "  • Per query: $0.001-0.005"
    ])
    
    # ============= SLIDE 17: Key Technologies =============
    add_content_slide("Key Technologies Deep Dive", [
        "1. PyMuPDF (PyMuPDF):",
        "   - Extracts text & metadata from PDF files",
        "   - Returns Document objects with page numbers",
        "",
        "2. LangChain:",
        "   - Framework for RAG pipelines",
        "   - Manages prompts, LLM calls, document splitting",
        "",
        "3. ChromaDB:",
        "   - Vector database for semantic search",
        "   - Stores embeddings with metadata",
        "",
        "4. OpenAI API:",
        "   - Text embeddings & LLM (ChatGPT)"
    ])
    
    # ============= SLIDE 18: Quality Assurance =============
    add_content_slide("Quality Assurance Features", [
        "Hallucination Prevention:",
        "  • System prompt: 'Use ONLY the policy context'",
        "  • Return 'not found in policy' if no relevant chunks",
        "  • Include source citations with page numbers",
        "",
        "Claim Accuracy:",
        "  • Extract verdict from response keywords",
        "  • Show relevant policy clauses to user",
        "  • Disclaimer: 'This is a pre-check only'",
        "",
        "Source Transparency:",
        "  • All answers include citations",
        "  • Users can expand to see original text"
    ])
    
    # ============= SLIDE 19: Limitations & Future Work =============
    add_content_slide("Limitations & Future Enhancements", [
        "Current Limitations:",
        "  • Depends on PDF quality (searchable text required)",
        "  • LLM might misinterpret policy language",
        "  • No multi-language support yet",
        "",
        "Potential Enhancements:",
        "  • Fine-tune LLM on insurance policies",
        "  • Add multi-language support",
        "  • Image OCR for scanned documents",
        "  • Database for policy comparisons",
        "  • Real-time updates from insurer",
        "  • Integration with claims processing system"
    ])
    
    # ============= SLIDE 20: Demo & Usage =============
    add_content_slide("Live Demo Workflow", [
        "1. Start app: streamlit run app.py",
        "2. Enter OpenAI API key (left sidebar)",
        "3. Upload health policy PDF (or click 'Load Sample')",
        "4. Click 'Index PDFs' → Wait for 'Ready!' message",
        "",
        "Tab 1: Policy Q&A",
        "  Q: 'What amount is covered for cataract surgery?'",
        "  Answer: Grounded response with page citations",
        "",
        "Tab 2: Claims Pre-Check",
        "  Fill: Diagnosis, Treatment, Hospital Type, Amount",
        "  Result: LIKELY COVERED / EXCLUDED / UNCLEAR"
    ])
    
    # ============= SLIDE 21: Summary & Conclusion =============
    add_content_slide("Key Takeaways", [
        "✓ RAG ensures grounded, accurate answers from real policy text",
        "✓ Modular code design: config → engine → app",
        "✓ Vector embeddings enable semantic similarity search",
        "✓ Streamlit provides intuitive UI without frontend code",
        "✓ Two main use cases: Q&A and pre-claim assessment",
        "✓ Highly configurable for different policies and use cases",
        "",
        "This is a production-ready, scalable solution for:",
        "  • Insurance customer support automation",
        "  • Claims pre-assessment",
        "  • Policy document Q&A for any industry"
    ])
    
    # Save presentation
    output_path = "Policy_Claims_Copilot_Presentation.pptx"
    prs.save(output_path)
    print(f"✓ Presentation created: {output_path}")
    print(f"✓ Total slides: {len(prs.slides)}")


if __name__ == "__main__":
    create_presentation()
    print("\n📊 PowerPoint presentation generated successfully!")
    print("📁 File: Policy_Claims_Copilot_Presentation.pptx")
    print("🎨 Ready for presentation!")
