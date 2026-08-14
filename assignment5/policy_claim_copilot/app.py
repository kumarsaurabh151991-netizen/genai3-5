"""
app.py - Policy & Claims Copilot
A simple Streamlit app that uses RAG + LLM to answer policy questions
and do a pre-check on insurance claims.
"""

import streamlit as st
import os
import tempfile

import config
from rag_engine import PolicyRAGEngine
from claims_checker import precheck_claim, extract_verdict

st.set_page_config(page_title="Policy & Claims Copilot", layout="wide")

# --- Session State Setup ---
if "engine" not in st.session_state:
    st.session_state.engine = None
if "chat" not in st.session_state:
    st.session_state.chat = []


# --- Sidebar ---
with st.sidebar:
    st.title("Policy & Claims Copilot")
    st.caption("RAG + LLM | Grounded Answers from Policy PDFs")
    st.divider()

    api_key = st.text_input("OpenAI API Key", type="password",
                            value=os.getenv("OPENAI_API_KEY", ""), placeholder="sk-...")
    model = st.selectbox("Model", ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"], index=0)

    st.divider()
    uploaded_files = st.file_uploader("Upload Policy PDF(s)", type=["pdf"], accept_multiple_files=True)
    index_btn = st.button("Index PDFs", disabled=not uploaded_files or not api_key)
    sample_btn = st.button("Load Sample Policy", disabled=not api_key)

    if st.session_state.engine and st.session_state.engine.is_ready():
        st.success("Policy indexed and ready!")

    st.divider()
    if st.button("Clear Chat"):
        st.session_state.chat = []
        st.rerun()
    if st.button("Reset Everything"):
        st.session_state.engine = None
        st.session_state.chat = []
        st.rerun()


# --- Helper: create or reuse the RAG engine ---
def get_engine():
    engine = st.session_state.engine
    if engine is None or engine.api_key != api_key or engine.model != model:
        engine = PolicyRAGEngine(api_key=api_key, model=model)
        engine.initialize()
        st.session_state.engine = engine
    return engine


# --- Helper: index PDFs ---
def index_pdfs(pdf_paths):
    engine = get_engine()
    with st.spinner("Reading and indexing PDF(s)..."):
        info = engine.load_and_index(pdf_paths)
    st.success(f"Done! Indexed {info['total_pages']} pages into {info['total_chunks']} chunks.")
    st.rerun()


# --- Load sample policy ---
if sample_btn and api_key:
    sample_path = os.path.join(config.SAMPLE_POLICY_DIR, config.SAMPLE_POLICY_NAME)
    if not os.path.exists(sample_path):
        with st.spinner("Generating sample policy PDF..."):
            from generate_sample_policy import generate_sample_policy
            generate_sample_policy(config.SAMPLE_POLICY_DIR)
    index_pdfs([sample_path])

# --- Index uploaded PDFs ---
if index_btn and uploaded_files and api_key:
    with tempfile.TemporaryDirectory() as tmp_dir:
        paths = []
        for f in uploaded_files:
            path = os.path.join(tmp_dir, f.name)
            with open(path, "wb") as out:
                out.write(f.getbuffer())
            paths.append(path)
        index_pdfs(paths)


# --- Guard: need API key and indexed docs ---
if not api_key:
    st.info("Enter your OpenAI API key in the sidebar to get started.")
    st.stop()

engine = st.session_state.engine
if engine is None or not engine.is_ready():
    st.info("Upload a policy PDF or click 'Load Sample Policy' in the sidebar.")
    st.stop()


# --- Main Tabs ---
st.title("Policy & Claims Copilot")
tab_qa, tab_claims = st.tabs(["Policy Q&A", "Claims Pre-Check"])


# =====================================================================
# TAB 1: Policy Q&A (Chat)
# =====================================================================
with tab_qa:
    st.write("Ask anything about the policy. Answers are grounded in exact policy clauses.")

    # Show chat history
    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("sources"):
                with st.expander(f"View {len(msg['sources'])} source clause(s)"):
                    for src in msg["sources"]:
                        st.markdown(f"**{src['file']} | Page {src['page']}** {src['section']}")
                        st.caption(src["content"][:400])

    # Chat input
    question = st.chat_input("Ask a question about the policy...")
    if question:
        st.session_state.chat.append({"role": "user", "content": question, "sources": []})
        with st.spinner("Searching policy..."):
            result = engine.query(question, mode="qa")
        st.session_state.chat.append({
            "role": "assistant",
            "content": result["answer"],
            "sources": result["sources"]
        })
        st.rerun()


# =====================================================================
# TAB 2: Claims Pre-Check
# =====================================================================
with tab_claims:
    st.write("Fill in claim details. The AI will check coverage against the policy document.")

    with st.form("claim_form"):
        col1, col2 = st.columns(2)
        with col1:
            diagnosis   = st.text_input("Diagnosis / Condition *", placeholder="e.g. Cataract")
            treatment   = st.text_input("Treatment / Procedure *", placeholder="e.g. Cataract Surgery")
            policy_start = st.text_input("Policy Start Date", placeholder="e.g. 01-Jan-2022")
            pre_existing = st.text_input("Pre-existing Conditions", placeholder="e.g. Diabetes")
        with col2:
            hospital_type  = st.selectbox("Hospital Type", ["Network Hospital (Cashless)",
                                                             "Non-Network Hospital (Reimbursement)"])
            hospitalization = st.selectbox("Hospitalization", ["Planned", "Emergency", "Day Care / OPD"])
            claim_amount   = st.text_input("Estimated Claim Amount", placeholder="e.g. 85000")
            additional_info = st.text_area("Additional Notes", height=68,
                                           placeholder="e.g. 58 years old, first-time claim")

        submitted = st.form_submit_button("Run Claims Pre-Check")

    if submitted:
        if not diagnosis.strip() or not treatment.strip():
            st.warning("Please fill in Diagnosis and Treatment fields.")
        else:
            claim_data = {
                "diagnosis": diagnosis, "treatment": treatment,
                "policy_start": policy_start, "pre_existing": pre_existing,
                "hospital_type": hospital_type, "hospitalization": hospitalization,
                "claim_amount": claim_amount, "additional_info": additional_info,
            }
            with st.spinner("Analysing claim against policy..."):
                result  = precheck_claim(engine, claim_data)
                verdict = extract_verdict(result["answer"])

            verdict_label = {
                "covered":  "LIKELY COVERED",
                "excluded": "LIKELY EXCLUDED",
                "unclear":  "UNCLEAR - VERIFY WITH INSURER",
            }.get(verdict, "SEE ASSESSMENT BELOW")

            st.subheader(f"Pre-Check Result: {verdict_label}")
            st.markdown(result["answer"])

            with st.expander("View source clauses used"):
                for src in result["sources"]:
                    st.markdown(f"**{src['file']} | Page {src['page']}** {src['section']}")
                    st.caption(src["content"][:400])

            with st.expander("View scenario sent to AI"):
                st.code(result["scenario"], language="text")
