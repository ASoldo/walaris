from fastapi import APIRouter, Request
from fastapi.responses import PlainTextResponse
from ..deps import get_vc
from ..config import CAM_DEVICE, VIDEO_URL, DET_THRESHOLD

router = APIRouter()


@router.get("/status")
def status(request: Request):
    vc = get_vc(request)
    src = VIDEO_URL if VIDEO_URL else f"/dev/video{CAM_DEVICE}"
    return {
        "system": "AirScout-Prototype",
        "status": "online",
        "ts": __import__("time").time().__int__(),
        "source": src,
        "has_camera": bool(vc and vc.read()),
        "det_threshold": DET_THRESHOLD,
    }


@router.get("/healthz")
def healthz(request: Request) -> PlainTextResponse:
    vc = get_vc(request)
    r = vc.read() if vc else None
    return PlainTextResponse("ok" if r else "warming", status_code=200 if r else 503)
