import asyncio
import json
import time
import cv2
from fastapi import APIRouter, WebSocket
from starlette.websockets import WebSocketDisconnect
from ..config import EMA_ALPHA, DET_THRESHOLD, EVENT_PERIOD

router = APIRouter()


@router.websocket("/ws/events")
async def ws_events(ws: WebSocket):
    await ws.accept()
    baseline: float | None = None
    try:
        while True:
            vc = ws.app.state.vc
            r = vc.read() if vc else None
            conf = 0.0
            detected = False
            if r:
                _, frame = r
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                mean = float(gray.mean())
                baseline = (
                    mean
                    if baseline is None
                    else (1 - EMA_ALPHA) * baseline + EMA_ALPHA * mean
                )
                delta = abs(mean - baseline)
                conf = min(delta / 25.0, 1.0)
                detected = conf >= DET_THRESHOLD

            evt = {
                "id": int(time.time()),
                "class": "object" if detected else "none",
                "conf": round(conf, 2),
            }
            try:
                await ws.send_text(json.dumps(evt))
            except WebSocketDisconnect:
                break
            except Exception:
                break

            await asyncio.sleep(EVENT_PERIOD)
    finally:
        pass
