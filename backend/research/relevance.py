import re
from datetime import datetime, timezone

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from research.semantic_similarity import calculate_semantic_similarity


def calculate_relevance_score(topic, video):
    topic_words = set(
        re.findall(r"\b\w+\b", topic.lower())
    )

    title = video.get("title", "").lower()
    description = video.get("description", "").lower()

    title_words = set(
        re.findall(r"\b\w+\b", title)
    )

    description_words = set(
        re.findall(r"\b\w+\b", description)
    )

    
    title_matches = len(topic_words & title_words)
    description_matches = len(topic_words & description_words)

    if topic_words:
        title_score = (title_matches / len(topic_words)) * 60
        description_score = (description_matches / len(topic_words)) * 20
    else:
        title_score = 0
        description_score = 0

    
    views = video.get("view_count", 0)
    likes = video.get("like_count", 0)
    comments = video.get("comment_count", 0)

    engagement_score = 0

    if views > 0:
        engagement_score += min(views / 1_000_000 * 10, 10)

    if likes > 0:
        engagement_score += min(likes / 100_000 * 5, 5)

    if comments > 0:
        engagement_score += min(comments / 10_000 * 5, 5)

    
    score = (
        title_score
        + description_score
        + engagement_score
    )

    return round(min(score, 100), 2)


def expand_terms(text):
    replacements = {
        "ai": "artificial intelligence",
        "ml": "machine learning",
        "dl": "deep learning",
        "nlp": "natural language processing",
    }

    words = text.lower().split()

    expanded = []

    for word in words:
        clean_word = word.strip(".,!?()[]{}:;\"'")

        expanded.append(clean_word)

        if clean_word in replacements:
            expanded.extend(replacements[clean_word].split())

    return " ".join(expanded)


def calculate_text_similarity(topic, video):
    topic_text = expand_terms(topic)

    title = video.get("title", "")
    description = video.get("description", "")

    video_text = expand_terms(
        f"{title} {description}"
    )

    if not video_text.strip():
        return 0.0

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform([
        topic_text,
        video_text
    ])

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(float(similarity * 100), 2)

def calculate_final_score(topic, video):
    keyword_score = calculate_relevance_score(topic, video)
    tfidf_score = calculate_text_similarity(topic, video)
    semantic_score = calculate_semantic_similarity(topic, video)

    
    content_score = (
    keyword_score * 0.10
    + tfidf_score * 0.20
    + semantic_score * 0.70
)


    views = video.get("view_count", 0)
    likes = video.get("like_count", 0)
    comments = video.get("comment_count", 0)

    engagement_score = 0

    if views > 0:
        engagement_score += min(
            (views / 1_000_000) * 10,
            10
        )

    if likes > 0:
        engagement_score += min(
            (likes / 100_000) * 5,
            5
        )

    if comments > 0:
        engagement_score += min(
            (comments / 10_000) * 5,
            5
        )

    engagement_score = engagement_score * 5

    
    final_score = (
        content_score * 0.80
        + engagement_score * 0.20
    )

    return round(min(final_score, 100), 2)

def rank_results(topic, results):
    ranked_results = []

    for video in results:
        score = calculate_final_score(topic, video)

        video_with_score = video.copy()
        video_with_score["relevance_score"] = score

        ranked_results.append(video_with_score)

    ranked_results.sort(
        key=lambda video: video["relevance_score"],
        reverse=True
    )

    return ranked_results