"""
rag_engine.py - Core RAG Pipeline

How it works (step by step):
  1. Load PDF pages using PyMuPDF
  2. Split pages into small text chunks
  3. Embed each chunk using OpenAI Embeddings and store in ChromaDB (vector store)
  4. On a query: find the most relevant chunks, then ask the LLM to answer using those chunks
"""

import os
from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import config


class PolicyRAGEngine:

    def __init__(self, api_key, model=None):
        self.api_key = api_key
        self.model = model or config.DEFAULT_LLM_MODEL
        self.embeddings = None
        self.vector_store = None
        self.llm = None

    def initialize(self):
        os.environ["OPENAI_API_KEY"] = self.api_key
        self.embeddings = OpenAIEmbeddings(model=config.EMBEDDING_MODEL, openai_api_key=self.api_key)
        self.llm = ChatOpenAI(model=self.model, temperature=0, openai_api_key=self.api_key)

    def load_and_index(self, pdf_paths):
        if not self.embeddings:
            self.initialize()

        # Step 1: Load all pages from each PDF
        all_docs = []
        for pdf_path in pdf_paths:
            pages = PyMuPDFLoader(pdf_path).load()
            for page in pages:
                page.metadata["source_file"] = Path(pdf_path).name
            all_docs.extend(pages)

        # Step 2: Split pages into chunks
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP,
        )
        chunks = splitter.split_documents(all_docs)

        # Step 3: Embed chunks and store in ChromaDB
        self.vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            collection_name=config.COLLECTION_NAME,
            persist_directory=config.CHROMA_DB_PATH,
        )

        return {"total_pages": len(all_docs), "total_chunks": len(chunks)}

    def query(self, question, mode="qa"):
        if not self.vector_store:
            raise ValueError("No documents indexed yet.")

        # Step 4a: Retrieve the top matching chunks from the vector store
        docs = self.vector_store.as_retriever(
            search_kwargs={"k": config.TOP_K_RETRIEVAL}
        ).invoke(question)

        if not docs:
            return {"answer": "No relevant information found in the policy.", "sources": [], "mode": mode}

        # Step 4b: Build context text from the retrieved chunks (with source labels)
        context = ""
        sources = []
        for i, doc in enumerate(docs):
            page_num = doc.metadata.get("page", 0) + 1
            source_file = doc.metadata.get("source_file", "Policy")
            section = _get_section_hint(doc.page_content)
            context += f"[Source {i+1} | {source_file} | Page {page_num}{section}]\n{doc.page_content}\n\n---\n\n"
            sources.append({"file": source_file, "page": page_num, "section": section, "content": doc.page_content})

        # Step 4c: Ask the LLM to answer using only the retrieved context
        system_prompt = config.SYSTEM_PROMPT_QA if mode == "qa" else config.SYSTEM_PROMPT_CLAIMS
        label = "QUESTION" if mode == "qa" else "CLAIM SCENARIO"

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", f"POLICY CONTEXT:\n{{context}}\n\n{label}:\n{{question}}\n\nAnswer based strictly on the context above."),
        ])

        answer = (prompt | self.llm | StrOutputParser()).invoke({"context": context, "question": question})
        return {"answer": answer, "sources": sources, "mode": mode}

    def is_ready(self):
        return self.vector_store is not None and self.llm is not None


def _get_section_hint(text):
    for line in text.strip().splitlines()[:3]:
        line = line.strip()
        if line and (line.lower().startswith(("section", "article", "clause")) or
                     (len(line) < 80 and line[0].isdigit())):
            return f" - {line[:60]}"
    return ""
