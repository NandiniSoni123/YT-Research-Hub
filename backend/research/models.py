from django.db import models
from django.contrib.auth.models import User


class ResearchSession(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="research_sessions",
        null=True,
        blank=True
    )

    original_query = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_query


class SearchQuery(models.Model):
    session = models.ForeignKey(
        ResearchSession,
        on_delete=models.CASCADE,
        related_name="search_queries"
    )
    query = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.query
    
class VideoResult(models.Model):
    search_query = models.ForeignKey(
        SearchQuery,
        on_delete=models.CASCADE,
        related_name="videos"
    )

    video_id = models.CharField(max_length=50)
    title = models.CharField(max_length=500)
    description = models.TextField(blank=True)
    channel_title = models.CharField(max_length=255)
    published_at = models.DateTimeField()

    view_count = models.BigIntegerField(default=0)
    like_count = models.BigIntegerField(default=0)
    comment_count = models.BigIntegerField(default=0)
    

    duration = models.CharField(max_length=50, blank=True)
    relevance_score = models.FloatField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    
class Search(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="searches")
    keyword = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.keyword