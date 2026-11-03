import uuid
import redis.asyncio as redis
from fastapi import Request, HTTPException
from core.config import settings

# Подключение к Redis
redis_client = redis.Redis(
    host=settings.REDIS_HOST, 
    port=settings.REDIS_PORT, 
    decode_responses=True
)

async def create_session(user_id: int) -> str:
    session_id = str(uuid.uuid4())
    # Храним в Redis: ключ session:{id}, значение — user_id, TTL 1 час
    await redis_client.setex(f"session:{session_id}", 3600, str(user_id))
    return session_id

async def get_current_user_optional(request: Request) -> int | None:
    """Для GET запросов. Возвращает ID или None, если не авторизован."""
    session_id = request.cookies.get("session_id")
    if not session_id:
        return None
    user_id = await redis_client.get(f"session:{session_id}")
    return int(user_id) if user_id else None

async def get_current_user_required(request: Request) -> int:
    """Для POST/PUT/DELETE. Кидает 401, если не авторизован."""
    user_id = await get_current_user_optional(request)
    if user_id is None:
        raise HTTPException(status_code=401, detail="Необходима авторизация")
    return user_id