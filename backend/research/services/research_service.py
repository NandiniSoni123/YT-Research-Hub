from research.query_engine import generate_research_queries
from research.services.youtube_service import search_youtube
from research.services.youtube_service import (
    search_youtube,
    get_video_details
)
from research.models import ResearchSession, SearchQuery, VideoResult
from research.relevance import calculate_final_score


def research_topic(topic, max_queries=3, results_per_query=5):
    queries = generate_research_queries(topic)

    selected_queries = queries[:max_queries]

    all_results = []
    seen_video_ids = set()

    for query in selected_queries:
        results = search_youtube(query, results_per_query)

        for result in results:
            video_id = result["video_id"]

            if video_id not in seen_video_ids:
                result["search_query"] = query
                all_results.append(result)
                seen_video_ids.add(video_id)

    video_ids = [result["video_id"] for result in all_results]

    video_details = get_video_details(video_ids)

    for result in all_results:
        details = video_details.get(result["video_id"], {})
        result.update(details)

  
    for result in all_results:
        result["relevance_score"] = calculate_final_score(
            topic,
            result
        )

    
    all_results = sorted(
        all_results,
        key=lambda x: x["relevance_score"],
        reverse=True
    )

   
    all_results = all_results[:10]

    return all_results


def save_research_results(user, topic, results):
    session = ResearchSession.objects.create(
        user=user,
        original_query=topic
    )

    queries = {}

    for result in results:
        query_text = result["search_query"]

        if query_text not in queries:
            queries[query_text] = SearchQuery.objects.create(
                session=session,
                query=query_text
            )

        search_query = queries[query_text]

        relevance_score = calculate_final_score(
            topic,
            result
        )

        VideoResult.objects.create(
            search_query=search_query,
            video_id=result["video_id"],
            title=result["title"],
            description=result.get("description", ""),
            channel_title=result["channel_title"],
            published_at=result["published_at"],
            view_count=result.get("view_count", 0),
            like_count=result.get("like_count", 0),
            comment_count=result.get("comment_count", 0),
            duration=result.get("duration", ""),
            relevance_score=relevance_score
        )

    return session