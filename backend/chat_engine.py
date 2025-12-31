from transformers import pipeline
from rag.retriever import retrieve_context
from nlp.emotion import detect_emotion
from nlp.context import detect_context
from nlp.pattern import detect_pattern
from analytics.emotion_log import log_event

# ---- Load LLM ----
llm = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    device_map="cpu",
    max_new_tokens=150,
    temperature=0.5,
    top_p=0.9,
    do_sample=True
)

# ---- Clean model output ----
def clean_response(text: str) -> str:
    if "User says:" in text:
        text = text.split("User says:")[-1]
    return text.strip()

# ---- Main Aura Logic ----
def aura_chat(user_message: str, user_id: str) -> str:
    # NLP analysis
    emotion = detect_emotion(user_message)
    context_label = detect_context(user_message)
    pattern = detect_pattern(user_message)

    # Safe logging (labels only, no raw text)
    log_event(
        user_id=user_id,
        emotion=emotion,
        context=context_label,
        pattern=pattern
    )

    # Mood-aware RAG
    rag_context = retrieve_context(
        query=user_message,
        mood=emotion
    )

    prompt = f"""
You are Aura, a calm and supportive mental wellness assistant.
You respond gently, empathetically, and practically.

Detected emotion: {emotion}
Life context: {context_label}

Trusted mental health knowledge:
{rag_context}

User says:
{user_message}

Respond with empathy and helpful guidance.
"""

    output = llm(prompt)[0]["generated_text"]
    return clean_response(output)
