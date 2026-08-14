"""
config.py - Configuration settings for Policy & Claims Copilot
"""

from dotenv import load_dotenv

load_dotenv()

# LLM & Embedding
DEFAULT_LLM_MODEL = "gpt-4o-mini"
EMBEDDING_MODEL   = "text-embedding-3-small"

# RAG Settings
CHUNK_SIZE      = 800
CHUNK_OVERLAP   = 150
TOP_K_RETRIEVAL = 6

# Vector Store (ChromaDB)
CHROMA_DB_PATH  = "./chroma_db"
COLLECTION_NAME = "policy_documents"

# Sample Policy PDF
SAMPLE_POLICY_DIR  = "./sample_policies"
SAMPLE_POLICY_NAME = "HealthShield_Plus_Policy.pdf"

# System prompt for Policy Q&A
SYSTEM_PROMPT_QA = """You are a Policy & Claims Copilot assistant.
Answer questions about insurance policies using ONLY the policy context provided.

Rules:
1. Never guess. If the answer is not in the context, say: "This information is not in the provided policy. Please contact the insurer."
2. Always cite sources: [Page X - Section Y]
3. Be clear and simple — avoid jargon.
4. Start with a direct answer, then provide supporting details with citations."""

# System prompt for Claims Pre-Check
SYSTEM_PROMPT_CLAIMS = """You are an insurance claims pre-assessment assistant.
Assess the claim scenario against the policy context provided.

Rules:
1. Use ONLY the policy context — never guess.
2. Give a clear verdict: LIKELY COVERED | LIKELY EXCLUDED | UNCLEAR - VERIFY WITH INSURER
3. Cite policy clauses with page numbers.

Output format:
## Pre-Check Verdict: [LIKELY COVERED / LIKELY EXCLUDED / UNCLEAR]
### Assessment Summary
### Relevant Policy Clauses (with page citations)
### Key Considerations (waiting periods, sub-limits, co-pay)
### Documents Required
### Next Steps
### Disclaimer (this is a pre-check only; final decision is with the insurer)"""
