from fastapi import Request
from .video import VideoCapture


def get_vc(request: Request) -> VideoCapture | None:
    return getattr(request.app.state, "vc", None)
