import os
from langchain_chroma import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from rag.embeddings import load_embeddings

DB_DIR = "aura_db"
KNOWLEDGE_DIR = "knowledge"

def build_vector_db():
    embeddings = load_embeddings()
    docs = []

    for file in os.listdir(KNOWLEDGE_DIR):
        if file.endswith(".txt"):
            with open(os.path.join(KNOWLEDGE_DIR, file), "r", encoding="utf-8") as f:
                docs.append(Document(page_content=f.read()))

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,                                          
        persist_directory=DB_DIR
    )

def retrieve_context(query: str, k: int = 2) -> str:
    embeddings = load_embeddings()
    db = Chroma(
        persist_directory=DB_DIR,
        embedding_function=embeddings
    )

    docs = db.similarity_search(query, k=k)
    return "\n".join(d.page_content for d in docs)
