def calculate_analytics(results):
    if not results:
        return {
            "total_videos": 0,
            "average_relevance_score": 0,
            "average_views": 0,
            "average_likes": 0,
            "average_comments": 0,
        }

    total_videos = len(results)
    
    total_engagement = sum(
        (
        video.get("like_count", 0)
        + video.get("comment_count", 0)
    )
    / video.get("view_count", 1)
    * 100
    for video in results
)
    average_engagement = total_engagement / total_videos

    average_relevance_score = sum(
        video.get("relevance_score", 0)
        for video in results
    ) / total_videos

    average_views = sum(
        video.get("view_count", 0)
        for video in results
    ) / total_videos

    average_likes = sum(
        video.get("like_count", 0)
        for video in results
    ) / total_videos

    average_comments = sum(
        video.get("comment_count", 0)
        for video in results
    ) / total_videos

    highest_rated_video = max(
        results,
        key=lambda video: video.get("relevance_score", 0)
    )

    most_viewed_video = max(
        results,
        key=lambda video: video.get("view_count", 0)
    )

    return {
        "total_videos": total_videos,
        "average_relevance_score": round(average_relevance_score, 2),
        "average_views": round(average_views, 2),
        "average_likes": round(average_likes, 2),
        "average_comments": round(average_comments, 2),
        "average_engagement": round(average_engagement, 2),
        "highest_rated_video": {
            "title": highest_rated_video["title"],
            "score": highest_rated_video.get("relevance_score", 0),
        },
        "most_viewed_video": {
            "title": most_viewed_video["title"],
            "views": most_viewed_video.get("view_count", 0),
        },
    }