from fastapi import FastAPI
from .lifespan import lifespan
from .routes import router as api_router
from .errors import register_error_handlers
from .middleware import register_middleware

app = FastAPI(title="EO/IR Prototype", version="0.2.0", lifespan=lifespan)
register_middleware(app)
register_error_handlers(app)
app.include_router(api_router)
