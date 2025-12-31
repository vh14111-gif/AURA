import os
from langchain_chroma import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from .embeddings import load_embeddings

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
KNOWLEDGE_DIR = os.path.join(BASE_DIR, "knowledge")
DB_DIR = os.path.join(BASE_DIR, "aura_db")

def build_vector_db():
    embeddings = load_embeddings()
    docs = []

    for file in os.listdir(KNOWLEDGE_DIR):
        if file.endswith(".txt"):
            with open(os.path.join(KNOWLEDGE_DIR, file), "r", encoding="utf-8") as f:
                docs.append(
                    Document(
                        page_content=f.read(),
                        metadata={"source": file}
                    )
                )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_DIR
    )

    print("✅ Vector DB built successfully")

if __name__ == "__main__":
    build_vector_db()
