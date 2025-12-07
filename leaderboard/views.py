import json

from asgiref.sync import sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer, AsyncJsonWebsocketConsumer
from rest_framework.response import Response
from rest_framework.views import APIView



from leaderboard.service import update_user_score, get_leaderboard_page




class LeaderboardView(APIView):

    def get(self, request):
        page = int(request.GET.get('page', 1))
        page_size = int(request.GET.get("page_size", 20))

        return Response(get_leaderboard_page(page, page_size))


class UpdateLeaderBoard(AsyncJsonWebsocketConsumer):

    async def receive_json(self, content):
        user_id = int(content["user_id"])
        score = int(content["score"])

        new_rank = await sync_to_async(update_user_score)(user_id, score)

        await self.send_json({
            "user_id": user_id,
            "new_rank": new_rank,
            "score": score,
        })