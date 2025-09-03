from __future__ import annotations
import threading
import time
from typing import Optional, Tuple, Any
import cv2
from loguru import logger
from .config import VIDEO_URL


class VideoCapture:
    def __init__(
        self, device: int = 0, width: int = 640, height: int = 480, fps: int = 15
    ) -> None:
        self.device = device
        self.width = width
        self.height = height
        self.fps = fps
        self.cap: Optional[cv2.VideoCapture] = None
        self.frame: Any | None = None
        self.lock = threading.Lock()
        self.stop_flag = threading.Event()
        self.thread: Optional[threading.Thread] = None

    def start(self) -> None:
        if VIDEO_URL:
            self.cap = cv2.VideoCapture(VIDEO_URL, cv2.CAP_FFMPEG)
        else:
            self.cap = cv2.VideoCapture(self.device, cv2.CAP_V4L2)
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
            self.cap.set(cv2.CAP_PROP_FPS, self.fps)

        if not self.cap or not self.cap.isOpened():
            src = VIDEO_URL if VIDEO_URL else f"/dev/video{self.device}"
            raise RuntimeError(f"Failed to open video source: {src}")

        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()
        logger.info(f"Video capture started from {'URL' if VIDEO_URL else 'webcam'}")

    def _loop(self) -> None:
        assert self.cap is not None
        interval = 1.0 / max(self.fps, 1)
        while not self.stop_flag.is_set():
            ok, frame = self.cap.read()
            if ok:
                with self.lock:
                    self.frame = frame
            time.sleep(interval)

    def read(self) -> Optional[Tuple[bool, Any]]:
        with self.lock:
            if self.frame is None:
                return None
            return True, self.frame.copy()

    def stop(self) -> None:
        self.stop_flag.set()
        if self.thread:
            self.thread.join(timeout=2)
        if self.cap:
            self.cap.release()
        logger.info("Video capture stopped")
