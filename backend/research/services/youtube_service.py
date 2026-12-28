import os
import logging
from googleapiclient.discovery import build

logger = logging.getLogger(__name__)


def _get_mock_youtube_results(query, max_results=5):
    """Fallback generator when YouTube API key is missing, invalid or quota exceeded."""
    topics = [
        f"Ultimate Guide to {query.title()} (2026)",
        f"How I Mastered {query.title()} in 30 Days",
        f"5 Fatal Mistakes Everyone Makes With {query.title()}",
        f"Why {query.title()} is Trending Right Now",
        f"The Complete Roadmap for {query.title()} Success",
        f"Beginner to Pro: {query.title()} Tutorial",
    ]
    
    results = []
    for i, title in enumerate(topics[:max_results]):
        vid_id = f"demo_{abs(hash(query + str(i))) % 10000000}"
        results.append({
            "video_id": vid_id,
            "title": title,
            "description": f"In-depth analysis, tips, and step-by-step framework covering {query}. Learn best practices and algorithmic tips.",
            "channel_title": f"Creator Hub {i+1}",
            "published_at": "2026-03-01T12:00:00Z",
            "thumbnail_url": f"https://images.unsplash.com/photo-1611162617474-5b21e879e113?w=640&q=80",
            "view_count": 142000 * (i + 1),
            "like_count": 8900 * (i + 1),
            "comment_count": 420 * (i + 1),
            "duration": "PT12M45S",
        })
    return results


def search_youtube(query, max_results=10):
    api_key = os.getenv("YOUTUBE_API_KEY", "").strip()

    if api_key:
        try:
            youtube = build("youtube", "v3", developerKey=api_key)

            request = youtube.search().list(
                part="snippet",
                q=query,
                type="video",
                maxResults=max_results,
            )

            response = request.execute()
            results = []

            for item in response.get("items", []):
                snippet = item.get("snippet", {})
                thumbnails = snippet.get("thumbnails", {})
                thumb_url = (
                    thumbnails.get("high", {}).get("url")
                    or thumbnails.get("medium", {}).get("url")
                    or thumbnails.get("default", {}).get("url")
                    or "https://images.unsplash.com/photo-1611162617474-5b21e879e113?w=640&q=80"
                )

                results.append({
                    "video_id": item["id"]["videoId"],
                    "title": snippet.get("title", ""),
                    "description": snippet.get("description", ""),
                    "channel_title": snippet.get("channelTitle", ""),
                    "published_at": snippet.get("publishedAt", ""),
                    "thumbnail_url": thumb_url,
                })

            if results:
                return results
        except Exception as e:
            logger.warning(f"YouTube search API error or quota limit: {e}. Using fallback generator.")

    return _get_mock_youtube_results(query, max_results=max_results)


def get_video_details(video_ids):
    api_key = os.getenv("YOUTUBE_API_KEY", "").strip()
    if not api_key:
        return {}

    try:
        youtube = build("youtube", "v3", developerKey=api_key)

        request = youtube.videos().list(
            part="snippet,statistics,contentDetails",
            id=",".join(video_ids),
        )

        response = request.execute()
        details = {}

        for item in response.get("items", []):
            stats = item.get("statistics", {})
            content = item.get("contentDetails", {})
            snippet = item.get("snippet", {})
            thumbnails = snippet.get("thumbnails", {})
            thumb_url = (
                thumbnails.get("high", {}).get("url")
                or thumbnails.get("medium", {}).get("url")
                or thumbnails.get("default", {}).get("url")
            )

            details[item["id"]] = {
                "view_count": int(stats.get("viewCount", 0)),
                "like_count": int(stats.get("likeCount", 0)),
                "comment_count": int(stats.get("commentCount", 0)),
                "duration": content.get("duration", ""),
                "thumbnail_url": thumb_url,
            }

        return details
    except Exception as e:
        logger.warning(f"YouTube video details API error: {e}")
        return {}