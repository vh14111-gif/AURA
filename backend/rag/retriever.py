import os
from langchain_chroma import Chroma
from .embeddings import load_embeddings

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_DIR = os.path.join(BASE_DIR, "aura_db")

MOOD_HINTS = {
    "anxiety": "anxiety exam fear worry grounding calm",
    "stress": "stress burnout pressure fatigue sleep",
    "sadness": "sad loneliness emptiness self worth",
    "lonely": "friendship connection belonging rejection",
    "neutral": "mindfulness inner peace balance"
}

def retrieve_context(query: str, mood: str, k: int = 3) -> str:
    embeddings = load_embeddings()

    db = Chroma(
        persist_directory=DB_DIR,
        embedding_function=embeddings
    )

    mood_hint = MOOD_HINTS.get(mood.lower(), "")
    enhanced_query = f"{query}. {mood_hint}"

    docs = db.similarity_search(enhanced_query, k=k)
    return "\n\n".join(d.page_content for d in docs)
