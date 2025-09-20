import json
from typing import Any, Optional
from redis import Redis
from decouple import config
import pickle

redis_client = Redis(
    host=config('REDIS_HOST', default='localhost'),
    port=config('REDIS_PORT', default=6379, cast=int),
    db=config('REDIS_DB', default=0, cast=int),
    decode_responses=True
)

class RedisCache:
    @staticmethod
    def set_key(key: str, value: Any, expire: int = 3600):
        """Set a key in Redis with optional expiration (default 1 hour)"""
        if isinstance(value, (dict, list)):
            value = json.dumps(value)
        elif not isinstance(value, str):
            value = pickle.dumps(value)
            redis_client.set(key, value, ex=expire, decode_responses=False)
            return
        redis_client.set(key, value, ex=expire)

    @staticmethod
    def get_key(key: str, as_pickle: bool = False) -> Optional[Any]:
        """Get a key from Redis"""
        if as_pickle:
            value = redis_client.get(key, decode_responses=False)
            return pickle.loads(value) if value else None
        
        value = redis_client.get(key)
        if not value:
            return None
        
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value

    @staticmethod
    def delete_key(key: str):
        """Delete a key from Redis"""
        redis_client.delete(key)

    @staticmethod
    def clear_cache():
        """Clear all keys from Redis"""
        redis_client.flushdb()

# Cache decorators
def cache_response(expire: int = 3600):
    """Decorator to cache function responses"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            # Create cache key from function name and arguments
            cache_key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            
            # Try to get from cache
            cached_result = RedisCache.get_key(cache_key, as_pickle=True)
            if cached_result is not None:
                return cached_result
            
            # If not in cache, execute function and cache result
            result = await func(*args, **kwargs)
            RedisCache.set_key(cache_key, result, expire)
            return result
        return wrapper
    return decorator
