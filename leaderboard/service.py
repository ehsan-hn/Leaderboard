from heapq import heapify

import redis
from django.core.cache import cache
from django.db import transaction

from leaderboard.models import Leaderboard

def get_redis():
    return redis.Redis(host='localhost', port=6379, db=0)


def update_user_score(user_id: int, score: int) -> int:
    r = get_redis()
    r.zadd("leaderboard", {user_id: score})

    rank = r.zrevrank("leaderboard", user_id)
    if rank is None:
        return None
    return rank + 1

def get_leaderboard_page(page: int, page_size: int = 20):
    start = (page - 1) * page_size
    end = start + page_size - 1
    r = get_redis()
    rows = r.zrevrange("leaderboard", start, end, withscores=True)

    result = []
    for i, (user_id, score) in enumerate(rows):
        result.append({
            "user_id": int(user_id),
            "rank": start + i + 1,
            "score": int(score),
        })

    return result