from typing import Final
import os

CAM_DEVICE: Final[int] = int(os.getenv("CAM_DEVICE", "0"))
CAM_W: Final[int] = int(os.getenv("CAM_W", "640"))
CAM_H: Final[int] = int(os.getenv("CAM_H", "480"))
CAM_FPS: Final[int] = int(os.getenv("CAM_FPS", "15"))
VIDEO_URL: Final[str | None] = os.getenv("VIDEO_URL", "").strip() or None

DET_THRESHOLD: Final[float] = float(os.getenv("DET_THRESHOLD", "0.2"))
EMA_ALPHA: Final[float] = float(os.getenv("EMA_ALPHA", "0.02"))
EVENT_PERIOD: Final[float] = float(os.getenv("EVENT_PERIOD", "0.5"))
FAIL_ON_NO_CAMERA: Final[bool] = (
    os.getenv("FAIL_ON_NO_CAMERA", "false").lower() == "true"
)
