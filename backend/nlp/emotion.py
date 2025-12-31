from transformers import pipeline

emotion_model = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", return_all_scores=False)

def detect_emotion(text: str) -> str:
    result = emotion_model(text)
    return result[0]["label"].lower() if result else "neutral"
