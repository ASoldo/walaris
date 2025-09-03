# Walaris EO/IR Prototype Service

Prototype FastAPI service for EO/IR (Electro-Optical / Infrared) video capture and basic object detection.
Runs locally with a webcam, in Docker, or in Minikube/Kubernetes for demo scenarios.

---

## Features

* **Health & Status**

  * `/status` → JSON system status
  * `/healthz` → plain text health probe

* **Video Endpoints**

  * `/frame.jpg` → latest single frame (JPEG)
  * `/stream.mjpg` → MJPEG live stream (browser-friendly)

* **WebSocket Events**

  * `/ws/events` → detection events with brightness-based confidence score

Example event:

```json
{
  "id": 1755637069,
  "class": "object",
  "conf": 0.22
}
```

---

## Project Layout

```
.
├── src/
│   └── eo_ir_service/
│       ├── __init__.py
│       ├── app.py          # FastAPI app setup
│       ├── config.py       # Configuration constants
│       ├── lifespan.py     # Startup/shutdown lifecycle
│       ├── middleware.py   # Request logging
│       ├── video.py        # VideoCapture abstraction
│       ├── routes/
│       │   ├── __init__.py
│       │   ├── status.py   # /status & /healthz
│       │   ├── frame.py    # /frame.jpg
│       │   ├── stream.py   # /stream.mjpg
│       │   └── events.py   # /ws/events
│       └── errors.py       # Error handlers (CancelledError etc.)
├── pyproject.toml          # uv project definition
├── uv.lock                 # locked dependencies
├── Dockerfile              # container build
├── justfile                # dev automation commands
└── README.md               # instructions
```

---

## Local Development

### Prerequisites

* Linux with `/dev/video0`
* Python 3.13+
* [`uv`](https://docs.astral.sh/uv/) dependency manager

### Install dependencies

```sh
uv sync
```

### Run service

```sh
uv run uvicorn eo_ir_service.app:app --app-dir src --reload --host 0.0.0.0 --port 8080
```

### Test endpoints

* `http://127.0.0.1:8080/status`
* `http://127.0.0.1:8080/frame.jpg`
* `http://127.0.0.1:8080/stream.mjpg`
* `ws://127.0.0.1:8080/ws/events`

---

## Docker

### Build

```sh
docker build -f src/eo_ir_service/Dockerfile -t walaris/eo-ir-service:dev .
```

or

```sh
TAG="dev-$(date +%Y%m%d%H%M)"                  
docker build \
  -f src/eo_ir_service/Dockerfile \
  -t walaris/eo-ir-service:${TAG} \
  .
```

### Run (with webcam passthrough)

```sh
VIDEO_GID="$(getent group video | cut -d: -f3)"

docker run --rm -p 8080:8080 --name eo-ir \
  --device /dev/video0:/dev/video0 \
  --group-add "$VIDEO_GID" \
  -e CAM_DEVICE=0 -e CAM_W=640 -e CAM_H=480 -e CAM_FPS=15 \
  -e FAIL_ON_NO_CAMERA=false \
  walaris/eo-ir-service:dev-202508312232
```

Access endpoints at `http://127.0.0.1:8080`.

---

## Kubernetes / Minikube

### Load image into Minikube

```sh
minikube image load walaris/eo-ir-service:dev
```

### Deploy

Use manifests under `src/eo_ir_service/k8s/` to create Deployment, Service, and Route.

---

## WebSocket Testing

```sh
wscat -c ws://127.0.0.1:8080/ws/events
```
