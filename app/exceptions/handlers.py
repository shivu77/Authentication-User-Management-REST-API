from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.utils.logger import get_logger


def register_exception_handlers(app: FastAPI):
    log = get_logger("app.exceptions")

    async def http_exception_handler(request: Request, exc: HTTPException):
        log.error(f"HTTPException: {exc.detail}", exc_info=True)
        return JSONResponse(
            status_code=exc.status_code,
            content={"status": "error", "detail": str(exc.detail)},
        )

    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        log.error("RequestValidationError", exc_info=True)
        return JSONResponse(
            status_code=422,
            content={"status": "validation_error", "errors": exc.errors()},
        )

    async def generic_exception_handler(request: Request, exc: Exception):
        log.error("Unhandled exception", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"status": "error", "detail": "Internal server error"},
        )

    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, generic_exception_handler)

