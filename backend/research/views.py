from django.shortcuts import render

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .services.research_service import (
    research_topic,
    save_research_results
)

from research.analytics import calculate_analytics
from rest_framework.permissions import IsAuthenticated
from research.models import ResearchSession
from django.shortcuts import get_object_or_404
from .pagination import ResearchHistoryPagination, SearchPagination
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from django.db.models.functions import TruncDate
from rest_framework.views import APIView
from rest_framework import status
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from django.db.models.functions import TruncDate
from rest_framework.views import APIView
from rest_framework import status

from .models import Search
from .serializers import SearchSerializer



@api_view(["POST"])
@permission_classes([IsAuthenticated])
def research_api(request):
    topic = request.data.get("topic", "").strip()

    if not topic:
        return Response(
            {"error": "Topic is required"},
            status=400
        )

    # Save to Search history for dashboard analytics
    Search.objects.create(user=request.user, keyword=topic)

    results = research_topic(topic)
    analytics = calculate_analytics(results)

    session = save_research_results(request.user, topic, results)

    return Response({
        "session_id": session.id,
        "topic": topic,
        "analytics": analytics,
        "results": results
    })


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def research_history(request):
    sessions = ResearchSession.objects.filter(
        user=request.user
    ).order_by("-created_at")

    paginator = ResearchHistoryPagination()
    page = paginator.paginate_queryset(sessions, request)

    data = [
        {
            "id": session.id,
            "original_query": session.original_query,
            "created_at": session.created_at
        }
        for session in page
    ]

    return paginator.get_paginated_response(data)


@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def delete_research(request, session_id):
    session = get_object_or_404(
        ResearchSession,
        id=session_id,
        user=request.user
    )
    session.delete()
    return Response(
        {"message": "Research deleted successfully"},
        status=204
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def dashboard_api(request):

    user = request.user

    total_searches = ResearchSession.objects.filter(
        user=user
    ).count()

    week_ago = timezone.now() - timedelta(days=7)

    searches_this_week = ResearchSession.objects.filter(
        user=user,
        created_at__gte=week_ago
    ).count()

    recent_sessions = ResearchSession.objects.filter(
        user=user
    ).order_by("-created_at")[:5]

    recent_searches = []

    for session in recent_sessions:
        recent_searches.append({
            "id": session.id,
            "query": session.original_query,
            "created_at": session.created_at
        })

    top_keywords = (
        ResearchSession.objects
        .filter(user=user)
        .values("original_query")
        .annotate(count=Count("id"))
        .order_by("-count")[:5]
    )

    search_trend = (
        ResearchSession.objects
        .filter(user=user)
        .annotate(date=TruncDate("created_at"))
        .values("date")
        .annotate(count=Count("id"))
        .order_by("date")
    )

    return Response({
        "total_searches": total_searches,
        "searches_this_week": searches_this_week,
        "recent_searches": recent_searches,
        "top_keywords": top_keywords,
        "search_trend": search_trend
    })
    
class SearchListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        searches = Search.objects.filter(user=request.user)
        paginator = SearchPagination()
        page = paginator.paginate_queryset(searches, request)
        serializer = SearchSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = SearchSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class SearchDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        try:
            search = Search.objects.get(pk=pk, user=request.user)
        except Search.DoesNotExist:
            return Response(
                {"error": "Search not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        search.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user_searches = Search.objects.filter(user=request.user)

        total_searches = user_searches.count()

        now = timezone.now()
        week_ago = now - timedelta(days=7)
        two_weeks_ago = now - timedelta(days=14)
        this_week = user_searches.filter(created_at__gte=week_ago).count()
        previous_week = user_searches.filter(
            created_at__gte=two_weeks_ago,
            created_at__lt=week_ago,
        ).count()

        if previous_week:
            weekly_change = round(
                ((this_week - previous_week) / previous_week) * 100
            )
        else:
            weekly_change = None

        trend_start = timezone.localdate() - timedelta(days=6)
        daily_counts = {
            item["date"]: item["count"]
            for item in (
                user_searches
                .filter(created_at__date__gte=trend_start)
                .annotate(date=TruncDate("created_at"))
                .values("date")
                .annotate(count=Count("id"))
            )
        }
        search_trend = []
        for day_offset in range(7):
            day = trend_start + timedelta(days=day_offset)
            search_trend.append({
                "date": day.isoformat(),
                "label": day.strftime("%a"),
                "count": daily_counts.get(day, 0),
            })

        recent = user_searches.order_by('-created_at')[:5]
        recent_searches = [
            {
                "keyword": s.keyword,
                "time": s.created_at.strftime("%b %d, %I:%M %p"),
            }
            for s in recent
        ]

        top_keywords_qs = (
            user_searches.values('keyword')
            .annotate(count=Count('keyword'))
            .order_by('-count')[:5]
        )
        top_keywords = [
            {"keyword": item['keyword'], "count": item['count']}
            for item in top_keywords_qs
        ]

        return Response({
            "totalSearches": total_searches,
            "thisWeek": this_week,
            "weeklyChange": weekly_change,
            "savedCount": total_searches,
            "recentSearches": recent_searches,
            "topKeywords": top_keywords,
            "searchTrend": search_trend,
        })
