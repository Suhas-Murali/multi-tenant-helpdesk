import os
from motor.motor_asyncio import AsyncIOMotorClient
import redis.asyncio as aioredis

async def init_app(app):
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    redis_host = os.getenv("REDIS_HOST", "localhost")
    redis_port = int(os.getenv("REDIS_PORT", "6379"))

    mongo_client = AsyncIOMotorClient(mongo_uri)
    app.state.mongo = mongo_client["helpdesk_db"]  # database

    redis_client = aioredis.Redis(
        host=redis_host,
        port=redis_port,
        decode_responses=True
    )
    app.state.redis = redis_client
