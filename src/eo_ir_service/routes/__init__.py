from fastapi import APIRouter
from .status import router as status_router
from .frame import router as frame_router
from .stream import router as stream_router
from .events import router as events_router
from .misc import router as misc_router
from .hello import router as hello_router

router = APIRouter()
router.include_router(status_router)
router.include_router(frame_router)
router.include_router(stream_router)
router.include_router(events_router)
router.include_router(misc_router)
router.include_router(hello_router)

__all__ = ["router"]
