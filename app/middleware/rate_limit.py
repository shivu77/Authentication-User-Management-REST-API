import time
from typing import Dict
from fastapi import Request, HTTPException, status


def add_rate_limit_middleware(app, min_interval_ms: int = 100):
    last_seen: Dict[str, float] = {}

    @app.middleware("http")
    async def rate_limit(request: Request, call_next):
        ip = request.client.host if request.client else "unknown"
        now = time.time() * 1000.0
        prev = last_seen.get(ip, 0.0)
        if (now - prev) < min_interval_ms:
            raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail="Too Many Requests")
        last_seen[ip] = now
        return await call_next(request)

