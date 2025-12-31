def detect_context(text: str) -> str:
    keywords = {
        "exam": ["exam", "test", "marks", "results"],
        "sleep": ["sleep", "insomnia", "tired"],
        "family": ["dad", "mom", "family", "home"],
        "relationship": ["breakup", "love", "partner"],
        "work": ["job", "manager", "promotion"]
    }

    for context, words in keywords.items():
        if any(word in text.lower() for word in words):
            return context
    return "general"
