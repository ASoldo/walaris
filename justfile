set shell := ["bash", "-uc"]

sync:
    uv sync

precommit:
    uv run pre-commit install

lint:
    uv run ruff check .

typecheck:
    uv run basedpyright

test:
    uv run pytest -q

run-eo_ir_service: lint typecheck test
    uv run uvicorn eo_ir_service:app --app-dir src --reload --host 0.0.0.0 --port 8080

build-eo_ir_service tag="dev-0": lint typecheck test
    docker build -f src/eo_ir_service/Dockerfile -t walaris/eo-ir-service:{{tag}} .
    echo "Built walaris/eo-ir-service:{{tag}}"

docker-run-eo_ir_service tag="dev-1":
    VIDEO_GID="$(getent group video | cut -d: -f3 || echo 39)"; \
    echo "Tag={{tag}} VIDEO_GID=$${VIDEO_GID}"; \
    docker run --rm -p 8080:8080 --name eo-ir \
    --device /dev/video0:/dev/video0 \
    --group-add "$VIDEO_GID" \
    -e CAM_DEVICE=0 -e CAM_W=640 -e CAM_H=480 -e CAM_FPS=15 \
    -e FAIL_ON_NO_CAMERA=false \
    walaris/eo-ir-service:{{tag}}

