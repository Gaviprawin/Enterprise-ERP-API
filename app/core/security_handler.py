from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.security_exception import SecurityException


async def security_exception_handler(
    request: Request,
    exc: SecurityException
):
    return JSONResponse(
        status_code=400,
        content={
            "detail": exc.message
        }
    )