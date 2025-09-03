# src/eo_ir_service/errors.py
from __future__ import annotations
import asyncio
from typing import cast
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, PlainTextResponse, Response
from starlette.exceptions import HTTPException as StarletteHTTPException
from loguru import logger


async def global_exception_handler(request: Request, exc: Exception) -> Response:
    rid = request.headers.get("x-request-id", str(uuid4()))

    if isinstance(exc, asyncio.CancelledError):
        return PlainTextResponse("", status_code=499)

    if isinstance(exc, StarletteHTTPException):
        he = cast(StarletteHTTPException, exc)
        logger.warning(f"[{rid}] HTTP {he.status_code} {request.url.path}: {he.detail}")
        return JSONResponse(
            status_code=he.status_code,
            content={
                "error": {
                    "code": he.status_code,
                    "message": he.detail,
                    "request_id": rid,
                }
            },
        )

    if isinstance(exc, RequestValidationError):
        ve = cast(RequestValidationError, exc)
        logger.info(
            f"[{rid}] 422 validation error on {request.url.path}: {ve.errors()}"
        )
        return JSONResponse(
            status_code=422,
            content={
                "error": {
                    "code": 422,
                    "message": "validation failed",
                    "details": ve.errors(),
                    "request_id": rid,
                }
            },
        )

    logger.exception(f"[{rid}] unhandled exception on {request.url.path}")
    return JSONResponse(
        status_code=500,
        content={
            "error": {
                "code": 500,
                "message": "internal server error",
                "request_id": rid,
            }
        },
    )


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(Exception, global_exception_handler)


__all__ = ["register_error_handlers", "global_exception_handler"]
