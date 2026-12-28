from django.urls import path

from .views import (
    research_api,
    research_history,
    delete_research,
    dashboard_api,
    SearchListCreateView, SearchDeleteView, DashboardStatsView
)



urlpatterns = [
    path("research/", research_api, name="research-api"),
    path("history/", research_history, name="research-history"),
    path(
        "history/<int:session_id>/",
        delete_research,
        name="delete-research"
    ),
    path(
    "dashboard/",
    dashboard_api,
    name="dashboard"
    ),
    
    path("searches/", SearchListCreateView.as_view(), name="search-list-create"),
    path("searches/<int:pk>/", SearchDeleteView.as_view(), name="search-delete"),
    path("dashboard/stats/", DashboardStatsView.as_view(), name="dashboard-stats"),

]