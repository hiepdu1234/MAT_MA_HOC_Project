import os
import redis.asyncio as redis
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_KEY = os.getenv("REDIS_KEY")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6380" if REDIS_KEY else "6379"))

try:
    if REDIS_URL:
        redis_client = redis.from_url(REDIS_URL, decode_responses=True)
        redis_target = REDIS_URL
    elif REDIS_KEY:
        redis_client = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            password=REDIS_KEY,
            ssl=True,
            decode_responses=True,
        )
        redis_target = f"{REDIS_HOST}:{REDIS_PORT}"
    else:
        redis_client = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            decode_responses=True,
        )
        redis_target = f"{REDIS_HOST}:{REDIS_PORT}"
    print(f"Redis client initialized at {redis_target}")
except Exception as e:
    print(f"Redis initialization failed: {e}")
    redis_client = None

DRIVER_GEO_KEY = "drivers:online"
