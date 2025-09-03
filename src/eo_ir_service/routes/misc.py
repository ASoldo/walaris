from fastapi import APIRouter
from fastapi.responses import PlainTextResponse

router = APIRouter()


@router.get("/favicon.ico")
def favicon():
    return PlainTextResponse("", status_code=204)
