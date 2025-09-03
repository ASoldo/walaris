import asyncio
import cv2
from typing import AsyncGenerator
from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse, Response
from ..deps import get_vc

router = APIRouter()


@router.get("/stream.mjpg")
def stream_mjpeg(request: Request):
    vc = get_vc(request)
    if not vc:
        return Response(status_code=503)

    async def gen() -> AsyncGenerator[bytes, None]:
        boundary = b"--frame"
        while True:
            r = vc.read()
            if r:
                _, frame = r
                ok, buf = cv2.imencode(
                    ".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 70]
                )
                if ok:
                    yield (
                        boundary
                        + b"\r\nContent-Type: image/jpeg\r\n\r\n"
                        + buf.tobytes()
                        + b"\r\n"
                    )
            await asyncio.sleep(0.05)

    return StreamingResponse(
        gen(), media_type="multipart/x-mixed-replace; boundary=frame"
    )
