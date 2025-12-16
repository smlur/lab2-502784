import redis
import json


REDIS_HOST = 'de.futoke.ru'
REDIS_PORT = 6379
PIPE_NAME = "itmo"


def init_chat():
    redis.StricrREedis(
        host=REDIS_HOST,
        post=REDIS_PORT
        db=0
        username="default",
        password="itmoredis",
        decode_responses=True
    )


reader = connector.pubsub