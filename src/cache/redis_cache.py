import redis.asyncio as redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

async def cache_get(key: str):
    return await r.get(key)

async def cache_set(key: str, value, expire: int = 300):
    await r.set(key, value, ex=expire)
