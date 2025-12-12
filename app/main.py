from fastapi import FastAPI
from app.routes.auth_routes import router as auth_router
from app.routes.advanced_auth_routes import router as advanced_auth_router
from app.exceptions.handlers import register_exception_handlers
from app.utils.logger import get_logger
from app.middleware import rate_limit


app = FastAPI()

register_exception_handlers(app)
log = get_logger(__name__)

@app.middleware("http")
async def log_requests(request, call_next):
    log.info(f"Incoming Request: {request.method} {request.url}")
    response = await call_next(request)
    log.info(f"Completed Response: {response.status_code}")
    return response

rate_limit.add_rate_limit_middleware(app, min_interval_ms=100)

@app.get("/health")
async def health():
    return {"status": "ok"}


app.include_router(auth_router, prefix="/auth")
app.include_router(advanced_auth_router, prefix="/auth")
