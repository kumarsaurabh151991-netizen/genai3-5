"""
Simple PowerPoint Generator - Works with python-pptx
Policy & Claims Copilot Presentation
"""

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.enum.text import PP_ALIGN
    from pptx.dml.color import RGBColor
    
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Colors
    DARK_BLUE = RGBColor(31, 78, 121)
    LIGHT_BLUE = RGBColor(79, 129, 189)
    WHITE = RGBColor(255, 255, 255)
    BLACK = RGBColor(0, 0, 0)
    
    # Slide 1: Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BLUE
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    tf.text = "Policy & Claims Copilot"
    p = tf.paragraphs[0]
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(2))
    stf = subtitle_box.text_frame
    stf.text = "RAG-Powered Insurance Assistant\nCode-Level Deep Dive"
    sp = stf.paragraphs[0]
    sp.font.size = Pt(24)
    sp.font.color.rgb = LIGHT_BLUE
    sp.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Overview
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Overview"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    items = [
        "Problem: Customers struggle with complex insurance policies",
        "Solution: AI-powered assistant using RAG",
        "Two Main Features:",
        "  - Policy Q&A Chat with source citations",
        "  - Claims Pre-Check assessment",
        "Tech Stack: Python, Streamlit, LangChain, OpenAI, ChromaDB"
    ]
    
    for i, item in enumerate(items):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(18)
        p.font.color.rgb = BLACK
        p.space_before = Pt(6)
        p.space_after = Pt(6)
    
    # Slide 3: Architecture
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Architecture"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    arch_items = [
        "Streamlit UI (Web Interface)",
        "  - Policy Q&A Tab: Chat interface",
        "  - Claims Pre-Check Tab: Form-based",
        "",
        "RAG Engine (rag_engine.py)",
        "  - PDF Loading & Chunking",
        "  - Semantic Embeddings (OpenAI)",
        "  - Vector Database (ChromaDB)",
        "",
        "LLM Integration",
        "  - OpenAI ChatGPT API"
    ]
    
    for i, item in enumerate(arch_items):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_before = Pt(3)
        p.space_after = Pt(3)
    
    # Slide 4: RAG Pipeline
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "RAG Pipeline - How It Works"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    rag_items = [
        "Step 1: Load PDF Pages",
        "  Use PyMuPDF to extract text with metadata",
        "",
        "Step 2: Split into Chunks",
        "  Chunk size: 800 chars with 150-char overlap",
        "",
        "Step 3: Generate Embeddings",
        "  OpenAI text-embedding-3-small (1536-dim vectors)",
        "",
        "Step 4: Store in ChromaDB",
        "  Vector database for semantic search",
        "",
        "Step 5: Query Processing",
        "  Embed question, retrieve top-K chunks, call LLM"
    ]
    
    for i, item in enumerate(rag_items):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_before = Pt(2)
        p.space_after = Pt(2)
    
    # Slide 5: Key Features
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Key Features"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    features = [
        "Policy Q&A Chat:",
        "  - Upload PDFs, ask natural language questions",
        "  - Get answers grounded in policy text",
        "  - View source citations with page numbers",
        "",
        "Claims Pre-Check:",
        "  - Fill claim details (diagnosis, treatment, etc.)",
        "  - Get verdict: LIKELY COVERED / EXCLUDED / UNCLEAR",
        "  - See relevant policy clauses",
        "",
        "Production Ready:",
        "  - ~900 lines of clean Python code",
        "  - Comprehensive error handling"
    ]
    
    for i, item in enumerate(features):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_before = Pt(3)
        p.space_after = Pt(3)
    
    # Slide 6: Technology Stack
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Technology Stack"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    tech = [
        "Frontend: Streamlit (Web UI framework)",
        "",
        "Backend: Python with LangChain (RAG orchestration)",
        "",
        "PDF Processing: PyMuPDF (text extraction)",
        "",
        "Embeddings: OpenAI text-embedding-3-small",
        "",
        "LLM: OpenAI ChatGPT (gpt-4o-mini, gpt-4o, gpt-3.5-turbo)",
        "",
        "Vector Database: ChromaDB (semantic search)",
        "",
        "Configuration: python-dotenv (environment management)",
        "",
        "Presentation: python-pptx (PowerPoint generation)"
    ]
    
    for i, item in enumerate(tech):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(15)
        p.font.color.rgb = BLACK
        p.space_before = Pt(2)
        p.space_after = Pt(2)
    
    # Slide 7: Quick Start
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Quick Start (30 Seconds)"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    quickstart = [
        "Step 1: Install dependencies",
        "  pip install -r requirements.txt",
        "",
        "Step 2: Set up environment variables",
        "  copy .env.example .env",
        "  Add your OpenAI API key",
        "",
        "Step 3: Run the Streamlit app",
        "  streamlit run app.py",
        "",
        "Step 4: Upload a policy PDF",
        "  - Click 'Upload Policy PDF(s)'",
        "  - Click 'Index PDFs'",
        "  - Start asking questions or pre-check claims!"
    ]
    
    for i, item in enumerate(quickstart):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_before = Pt(2)
        p.space_after = Pt(2)
    
    # Slide 8: Project Files
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Project Files"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    files = [
        "Source Code (5 files):",
        "  - app.py: Streamlit web UI (192 lines)",
        "  - config.py: Configuration (45 lines)",
        "  - rag_engine.py: RAG core (120 lines)",
        "  - claims_checker.py: Claims logic (45 lines)",
        "  - generate_presentation.py: PPT generator",
        "",
        "Documentation (7 files):",
        "  - README.md: Complete guide (~10,000 words)",
        "  - QUICKSTART.md: 30-second setup",
        "  - PRESENTATION_GUIDE.md: PPT info",
        "  - Plus configuration and launcher files"
    ]
    
    for i, item in enumerate(files):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_before = Pt(2)
        p.space_after = Pt(2)
    
    # Slide 9: Code Architecture - app.py
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Code: app.py (Main Application)"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    appcode = [
        "Main Components:",
        "",
        "1. Session State Management",
        "   - Persistent engine across reruns",
        "   - Chat history accumulation",
        "",
        "2. Sidebar Controls",
        "   - API key input (with .env fallback)",
        "   - Model selection dropdown",
        "   - PDF upload & indexing",
        "",
        "3. Two Main Tabs",
        "   - Policy Q&A: Chat with grounded answers",
        "   - Claims Pre-Check: Form-based assessment"
    ]
    
    for i, item in enumerate(appcode):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(14)
        p.font.color.rgb = BLACK
        p.space_before = Pt(1)
        p.space_after = Pt(1)
    
    # Slide 10: Code Architecture - rag_engine.py
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Code: rag_engine.py (RAG Core)"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    ragcode = [
        "PolicyRAGEngine Class Methods:",
        "",
        "1. __init__(api_key, model)",
        "   - Initialize with API key and model",
        "",
        "2. initialize()",
        "   - Set up embeddings and LLM",
        "",
        "3. load_and_index(pdf_paths)",
        "   - Load PDFs -> Split chunks -> Embed -> Store",
        "   - Returns: {total_pages, total_chunks}",
        "",
        "4. query(question, mode)",
        "   - Retrieve context -> Build prompt -> Call LLM",
        "   - Returns: {answer, sources}",
        "",
        "5. is_ready()",
        "   - Check if engine is initialized"
    ]
    
    for i, item in enumerate(ragcode):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(12)
        p.font.color.rgb = BLACK
        p.space_before = Pt(1)
        p.space_after = Pt(1)
    
    # Slide 11: Code Architecture - config.py
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Code: config.py (Configuration)"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    configcode = [
        "Configuration Parameters:",
        "",
        "LLM Settings:",
        "  DEFAULT_LLM_MODEL = 'gpt-4o-mini'",
        "  EMBEDDING_MODEL = 'text-embedding-3-small'",
        "",
        "RAG Settings:",
        "  CHUNK_SIZE = 800 characters",
        "  CHUNK_OVERLAP = 150 characters",
        "  TOP_K_RETRIEVAL = 6 chunks",
        "",
        "Storage:",
        "  CHROMA_DB_PATH = './chroma_db'",
        "  COLLECTION_NAME = 'policy_documents'",
        "",
        "System Prompts:",
        "  SYSTEM_PROMPT_QA (for questions)",
        "  SYSTEM_PROMPT_CLAIMS (for pre-checks)"
    ]
    
    for i, item in enumerate(configcode):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(12)
        p.font.color.rgb = BLACK
        p.space_before = Pt(1)
        p.space_after = Pt(1)
    
    # Slide 12: Data Flow Example
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Data Flow Example: User Query"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    dataflow = [
        "User: 'What amount is covered for cataract surgery?'",
        "",
        "1. Streamlit captures input",
        "",
        "2. RAG Engine Processing:",
        "   a) Embed question into 1536-dim vector",
        "   b) Search ChromaDB for similar chunks (top-6)",
        "   c) Build prompt with context + question",
        "   d) Call OpenAI API with prompt",
        "",
        "3. Response Generation:",
        "   - Extract answer and source citations",
        "   - Format with page numbers and sections",
        "",
        "4. Display:",
        "   - Show answer in chat",
        "   - Make sources collapsible",
        "   - Allow user to view original text"
    ]
    
    for i, item in enumerate(dataflow):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(12)
        p.font.color.rgb = BLACK
        p.space_before = Pt(1)
        p.space_after = Pt(1)
    
    # Slide 13: Quality Assurance
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Quality Assurance"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    qa = [
        "Hallucination Prevention:",
        "  - System prompt: 'Use ONLY policy context'",
        "  - Return 'not found' if no relevant chunks",
        "  - Always include citations with page numbers",
        "",
        "Claim Accuracy:",
        "  - Extract verdict from keywords",
        "  - Show policy clauses used",
        "  - Disclaimer: Pre-check only",
        "",
        "Source Transparency:",
        "  - Every answer has sources",
        "  - Expandable source clauses",
        "  - Page numbers and sections",
        "",
        "Error Handling:",
        "  - API key validation",
        "  - PDF loading error handling",
        "  - LLM response validation"
    ]
    
    for i, item in enumerate(qa):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(12)
        p.font.color.rgb = BLACK
        p.space_before = Pt(1)
        p.space_after = Pt(1)
    
    # Slide 14: Performance & Costs
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Performance & Costs"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    perf = [
        "Time Estimates:",
        "  - PDF Indexing (100 pages): 10-30 seconds",
        "  - Query Response: 3-8 seconds",
        "  - Verdict Generation: 5-10 seconds",
        "",
        "OpenAI API Costs (Approximate):",
        "  - Embeddings: $0.02 per 1M tokens",
        "    (~$2-3 per 500-page document)",
        "  - Queries (gpt-4o-mini): $0.15 per 1M input tokens",
        "  - Per query: ~$0.001-0.005",
        "",
        "Monthly Estimates (100 queries/day):",
        "  - gpt-4o-mini: ~$30-50",
        "  - gpt-4o: ~$50-100",
        "",
        "Optimization:",
        "  - Use gpt-4o-mini for cost savings",
        "  - Reduce CHUNK_SIZE for faster indexing",
        "  - Cache embeddings with persistent DB"
    ]
    
    for i, item in enumerate(perf):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(11)
        p.font.color.rgb = BLACK
        p.space_before = Pt(1)
        p.space_after = Pt(1)
    
    # Slide 15: Use Cases
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Use Cases"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    usecases = [
        "Insurance Customer Support",
        "  - 24/7 automated policy Q&A",
        "  - Reduce support tickets",
        "  - Instant coverage verification",
        "",
        "Claims Automation",
        "  - Pre-claim validation",
        "  - Reduce false submissions",
        "  - Speed up processing",
        "",
        "Compliance & Training",
        "  - Policy education for employees",
        "  - Coverage verification",
        "  - Documentation for audits",
        "",
        "Scalable to Any Industry",
        "  - Loan policies, contracts, terms & conditions",
        "  - Any document-based Q&A system"
    ]
    
    for i, item in enumerate(usecases):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(13)
        p.font.color.rgb = BLACK
        p.space_before = Pt(2)
        p.space_after = Pt(2)
    
    # Slide 16: Advanced Features
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Advanced Features & Extensibility"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    advanced = [
        "Customization Options:",
        "  - Custom system prompts for different domains",
        "  - Model selection (gpt-4o-mini, gpt-4o, gpt-3.5-turbo)",
        "  - Configurable chunk size and retrieval count",
        "",
        "Extensibility:",
        "  - Add new query modes (summary, comparisons, etc.)",
        "  - Integrate with claim management systems",
        "  - Add multi-language support",
        "  - Image OCR for scanned documents",
        "",
        "Deployment Options:",
        "  - Streamlit Cloud (serverless)",
        "  - AWS/GCP/Azure (containerized)",
        "  - On-premises (private data)",
        "",
        "Security Enhancements:",
        "  - User authentication",
        "  - API rate limiting",
        "  - Audit logging"
    ]
    
    for i, item in enumerate(advanced):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(12)
        p.font.color.rgb = BLACK
        p.space_before = Pt(1)
        p.space_after = Pt(1)
    
    # Slide 17: Demo Workflow
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Demo Workflow"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    demo = [
        "Setup (1 minute):",
        "  1. streamlit run app.py",
        "  2. Enter OpenAI API key",
        "  3. Upload policy PDF or click 'Load Sample'",
        "  4. Click 'Index PDFs'",
        "",
        "Policy Q&A Demo (2 minutes):",
        "  Q: 'What amount is covered for cataract surgery?'",
        "  A: Grounded answer with page citations",
        "",
        "Claims Pre-Check Demo (2 minutes):",
        "  Input: Diagnosis, Treatment, Hospital Type, Amount",
        "  Output: LIKELY COVERED / EXCLUDED / UNCLEAR",
        "  Shows: Relevant policy clauses",
        "",
        "Total Demo Time: ~5 minutes"
    ]
    
    for i, item in enumerate(demo):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(13)
        p.font.color.rgb = BLACK
        p.space_before = Pt(2)
        p.space_after = Pt(2)
    
    # Slide 18: Key Takeaways
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Key Takeaways"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    takeaways = [
        "RAG ensures grounded, accurate answers",
        "",
        "Modular code design for easy customization",
        "",
        "Vector embeddings enable semantic search",
        "",
        "Streamlit provides intuitive UI without frontend",
        "",
        "Two clear use cases: Q&A and pre-check",
        "",
        "Production-ready, enterprise-grade code",
        "",
        "Comprehensive documentation included",
        "",
        "Highly scalable for any industry"
    ]
    
    for i, item in enumerate(takeaways):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(16)
        p.font.color.rgb = BLACK
        p.space_before = Pt(4)
        p.space_after = Pt(4)
        if item.startswith("RAG") or item.startswith("Vector") or item.startswith("Modular") or item.startswith("Streamlit") or item.startswith("Two") or item.startswith("Production") or item.startswith("Comprehensive") or item.startswith("Highly"):
            p.font.bold = True
    
    # Slide 19: Next Steps
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    tf = title_shape.text_frame
    tf.text = "Next Steps"
    p = tf.paragraphs[0]
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    tf.margin_left = Inches(0.3)
    
    content = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
    tf = content.text_frame
    tf.word_wrap = True
    
    nextsteps = [
        "Documentation:",
        "  - Start with QUICKSTART.md (5 minutes)",
        "  - Read README.md for full understanding (30 minutes)",
        "  - Review source code for implementation details",
        "",
        "Setup & Testing:",
        "  - Install Python 3.9+",
        "  - Follow setup_and_generate_ppt.bat",
        "  - Test with sample policy PDF",
        "",
        "Customization:",
        "  - Edit config.py for your needs",
        "  - Add custom system prompts",
        "  - Extend with additional features",
        "",
        "Deployment:",
        "  - Deploy to Streamlit Cloud",
        "  - Or deploy on your own servers"
    ]
    
    for i, item in enumerate(nextsteps):
        if i > 0:
            tf.add_paragraph()
        p = tf.paragraphs[i]
        p.text = item
        p.font.size = Pt(13)
        p.font.color.rgb = BLACK
        p.space_before = Pt(2)
        p.space_after = Pt(2)
    
    # Slide 20: Thank You
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BLUE
    
    thank_you = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(2))
    tf = thank_you.text_frame
    tf.text = "Thank You!"
    p = tf.paragraphs[0]
    p.font.size = Pt(60)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    subtitle = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(2))
    stf = subtitle.text_frame
    stf.word_wrap = True
    stf.text = "Policy & Claims Copilot\n\nProduction-Ready RAG Application\n\nQuestions?"
    sp = stf.paragraphs[0]
    sp.font.size = Pt(28)
    sp.font.color.rgb = LIGHT_BLUE
    sp.alignment = PP_ALIGN.CENTER
    
    # Save presentation
    output_file = "Policy_Claims_Copilot_Presentation.pptx"
    prs.save(output_file)
    
    print(f"\n✓ SUCCESS! PowerPoint presentation created!")
    print(f"✓ File: {output_file}")
    print(f"✓ Slides: 20")
    print(f"✓ Ready for presentation!")
    
except ImportError:
    print("\n✗ Error: python-pptx is not installed")
    print("Install it with: pip install python-pptx")
    print("\nThen run this script again: python generate_presentation_simple.py")
except Exception as e:
    print(f"\n✗ Error creating presentation: {e}")
    import traceback
    traceback.print_exc()
