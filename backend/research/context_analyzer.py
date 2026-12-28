import re


CONTEXT_GROUPS = {
    "finance": {
        "stocks",
        "investment",
        "investing",
        "trading",
        "market",
        "finance",
        "financial",
        "shares",
    },
    "education": {
        "course",
        "tutorial",
        "lesson",
        "learning",
        "education",
        "beginner",
    },
    "technology": {
        "technology",
        "software",
        "computer",
        "programming",
        "machine",
        "algorithm",
        "model",
    },
}


def extract_terms(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    stop_words = {
        "the", "a", "an", "and", "or", "is", "are",
        "what", "how", "why", "of", "to", "in", "for",
        "with", "on", "from", "this", "that", "it"
    }

    return {
        word
        for word in words
        if word not in stop_words and len(word) > 2
    }


def detect_context(video):
    text = (
        video.get("title", "") + " " +
        video.get("description", "")
    ).lower()

    detected = []

    for context, terms in CONTEXT_GROUPS.items():
        if any(term in text for term in terms):
            detected.append(context)

    return detected