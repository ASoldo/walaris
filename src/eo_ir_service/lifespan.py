from contextlib import asynccontextmanager
from typing import AsyncIterator
from fastapi import FastAPI
from loguru import logger

from .config import CAM_DEVICE, CAM_W, CAM_H, CAM_FPS, FAIL_ON_NO_CAMERA
from .video import VideoCapture


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    try:
        cam = VideoCapture(device=CAM_DEVICE, width=CAM_W, height=CAM_H, fps=CAM_FPS)
        cam.start()
        app.state.vc = cam
    except Exception as e:
        logger.error(f"Camera init failed: {e}. Running in no-camera mode.")
        if FAIL_ON_NO_CAMERA:
            raise
        app.state.vc = None
    yield
    vc = getattr(app.state, "vc", None)
    if vc:
        vc.stop()
