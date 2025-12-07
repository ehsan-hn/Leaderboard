from django.urls import re_path
from .views import UpdateLeaderBoard

websocket_urlpatterns = [
    re_path(r"ws/leaderboard/$", UpdateLeaderBoard.as_asgi()),
]