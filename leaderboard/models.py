from django.db import models

# Create your models here.


class Leaderboard(models.Model):
    user_id = models.BigIntegerField(unique=True, primary_key=True)
    score = models.BigIntegerField(default=0)
    rank = models.IntegerField(default=0)
