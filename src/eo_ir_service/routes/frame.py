import cv2
from fastapi import APIRouter, Request
from fastapi.responses import Response
from ..deps import get_vc

router = APIRouter()


@router.get("/frame.jpg")
def frame_jpeg(request: Request) -> Response:
    vc = get_vc(request)
    if not vc:
        return Response(status_code=503)
    r = vc.read()
    if not r:
        return Response(status_code=503)
    _, frame = r
    ok, buf = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 80])
    if not ok:
        return Response(status_code=500)
    return Response(content=buf.tobytes(), media_type="image/jpeg")
