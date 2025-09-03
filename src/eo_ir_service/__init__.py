"""EO/IR Prototype package.

Exposes the FastAPI `app` for ASGI servers like Uvicorn via
`uvicorn eo_ir_service:app`.
"""

from .app import app

__all__ = ["app"]
