from fastapi import APIRouter, Response

router = APIRouter()


@router.get("/hello")
def hello() -> Response:
    return Response(content="<h1>Hello</h1>", media_type="text/html")
