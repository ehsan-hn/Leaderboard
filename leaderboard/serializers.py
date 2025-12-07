from rest_framework.serializers import ModelSerializer
from leaderboard.models import Leaderboard

def UserRankSerializer(ModelSerializer):
    class Meta:
        model = Leaderboard
        fields = '__all__'
