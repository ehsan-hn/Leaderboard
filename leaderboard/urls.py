from django.urls import path, re_path

from leaderboard.views import LeaderboardView, UpdateLeaderBoard

urlpatterns = [
    path("leaderboard/", LeaderboardView.as_view(), name="leaderboard"),
]