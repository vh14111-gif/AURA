def detect_pattern(text: str) -> str:
    patterns = {
        "self_blame": ["my fault", "i’m useless", "i always ruin things"],
        "panic_loop": ["i can't", "i'm scared", "it's happening again"],
        "sleep_issues": ["can't sleep", "awake all night", "bad dreams"]
    }

    for label, triggers in patterns.items():
        if any(t in text.lower() for t in triggers):
            return label
    return "neutral"
