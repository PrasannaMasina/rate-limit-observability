import os
import time
import redis
from fastapi import Request, HTTPException
from loguru import logger

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

CAPACITY = int(os.getenv("RATE_LIMIT_CAPACITY", 10))
REFILL_RATE = float(os.getenv("RATE_LIMIT_REFILL_RATE", 1))

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)


def get_client_id(request: Request):
    return request.client.host


async def rate_limit(request: Request):
    client_id = get_client_id(request)
    key = f"bucket:{client_id}"

    now = time.time()

    bucket = r.hgetall(key)

    tokens = float(bucket.get("tokens", CAPACITY))
    last_refill = float(bucket.get("last_refill", now))

    # refill
    elapsed = now - last_refill
    tokens = min(CAPACITY, tokens + elapsed * REFILL_RATE)

    if tokens < 1:
        reset_time = int(now + (1 - tokens) / REFILL_RATE)

        logger.warning("rate_limit_exceeded", client=client_id)

        raise HTTPException(
            status_code=429,
            detail="Too Many Requests",
            headers={
                "X-RateLimit-Limit": str(CAPACITY),
                "X-RateLimit-Remaining": str(int(tokens)),
                "X-RateLimit-Reset": str(reset_time),
            },
        )

    tokens -= 1

    r.hset(
        key,
        mapping={
            "tokens": tokens,
            "last_refill": now,
        },
    )

    r.expire(key, 3600)

    request.state.rate_limit_remaining = int(tokens)