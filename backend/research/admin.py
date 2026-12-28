from django.contrib import admin
from .models import ResearchSession, SearchQuery, VideoResult


@admin.register(ResearchSession)
class ResearchSessionAdmin(admin.ModelAdmin):
    list_display = ("id", "original_query", "created_at")
    search_fields = ("original_query",)
    ordering = ("-created_at",)


@admin.register(SearchQuery)
class SearchQueryAdmin(admin.ModelAdmin):
    list_display = ("id", "query", "session", "created_at")
    search_fields = ("query",)
    list_filter = ("created_at",)
    ordering = ("-created_at",)


@admin.register(VideoResult)
class VideoResultAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "channel_title",
        "view_count",
        "like_count",
        "comment_count",
        "relevance_score",
        "created_at",
    )
    search_fields = ("title", "channel_title", "video_id")
    list_filter = ("channel_title",)
    ordering = ("-relevance_score",)