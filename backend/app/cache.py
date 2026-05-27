from functools import lru_cache
import json
from typing import Any, Optional
import aioredis
from app.config import settings

class CacheManager:
    def __init__(self):
        self.cache = {}  # In-memory cache for development
        self.redis = None
    
    async def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        return self.cache.get(key)
    
    async def set(self, key: str, value: Any, ttl: int = 3600) -> None:
        """Set value in cache with TTL"""
        self.cache[key] = value
    
    async def delete(self, key: str) -> None:
        """Delete value from cache"""
        if key in self.cache:
            del self.cache[key]
    
    async def clear(self) -> None:
        """Clear all cache"""
        self.cache.clear()

cache_manager = CacheManager()

def cache_key(*args, **kwargs) -> str:
    """Generate cache key from function arguments"""
    key_parts = [str(arg) for arg in args]
    key_parts.extend([f"{k}={v}" for k, v in sorted(kwargs.items())])
    return ":".join(key_parts)
