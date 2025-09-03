# syntax=docker/dockerfile:1.7
FROM python:3.13-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/app/src \
    CAM_DEVICE=0 CAM_W=640 CAM_H=480 CAM_FPS=15 \
    DET_THRESHOLD=0.5 EMA_ALPHA=0.02 EVENT_PERIOD=0.5

# headless OpenCV runtime
RUN apt-get update && apt-get install -y --no-install-recommends \
    libglib2.0-0 \
    libv4l-0 \
 && rm -rf /var/lib/apt/lists/*


WORKDIR /app

FROM base AS build
# uv to manage deps
RUN python -m pip install --no-cache-dir uv
COPY pyproject.toml uv.lock ./
# create project venv at /app/.venv and install deps there
RUN uv sync --frozen --no-dev
COPY src ./src
RUN /app/.venv/bin/python -m compileall -q /app/src

FROM base AS runtime
RUN useradd -m -u 10001 appuser
COPY --from=build /app /app
# make venv binaries available
ENV PATH="/app/.venv/bin:${PATH}"
RUN chown -R appuser:appuser /app
USER appuser

EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD [ "python", "-c", "import socket; socket.create_connection(('127.0.0.1',8080),2).close()" ]

CMD [ "uvicorn", "eo_ir_service.app:app", "--host", "0.0.0.0", "--port", "8080" ]
