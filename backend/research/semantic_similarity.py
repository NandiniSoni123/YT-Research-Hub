from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_semantic_similarity(topic, video):
    """
    Calculates semantic similarity between the research topic
    and a YouTube video's title + description.
    """

    video_text = (
        video.get("title", "") + " " +
        video.get("description", "")
    )

    embeddings = model.encode(
        [topic, video_text]
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return round(float(similarity) * 100, 2)