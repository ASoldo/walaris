from __future__ import annotations
import time
from uuid import uuid4
from fastapi import FastAPI, Request
from fastapi.responses import Response
from loguru import logger
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint


class RequestContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        rid = request.headers.get("x-request-id") or str(uuid4())
        start = time.perf_counter()
        response: Response | None = None
        try:
            response = await call_next(request)
        except Exception:
            logger.exception(
                f"[{rid}] middleware caught unhandled error {request.method} {request.url.path}"
            )
            raise
        finally:
            dur_ms = (time.perf_counter() - start) * 1000
            code = response.status_code if response else "ERR"
            logger.info(
                f"[{rid}] {request.method} {request.url.path} -> {code} in {dur_ms:.1f}ms"
            )
        if response:
            response.headers["x-request-id"] = rid
            return response
        return Response(status_code=500)


def register_middleware(app: FastAPI) -> None:
    app.add_middleware(RequestContextMiddleware)


__all__ = ["register_middleware", "RequestContextMiddleware"]
