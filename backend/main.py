"""Standalone semantic 3D Gaussian editor backend."""

import logging
import os
import threading
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api import projects, realtime_detection, segmentation
from backend.core.config import LAYER_DIR, PROJECT_DIR, resolve_cors
from backend.detection.realtime_service import realtime_detection_service

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    PROJECT_DIR.mkdir(parents=True, exist_ok=True)
    LAYER_DIR.mkdir(parents=True, exist_ok=True)
    if os.getenv("REALTIME_YOLO_WARMUP", "0") == "1":
        threading.Thread(
            target=realtime_detection_service.warmup,
            name="realtime-yolo-warmup",
            daemon=True,
        ).start()
    yield


app = FastAPI(
    title="Qg Semantic 3D Editor",
    description="Open-vocabulary semantic segmentation and Gaussian layer editing",
    version="0.1.0",
    lifespan=lifespan,
)

origins, credentials, origin_regex = resolve_cors()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_origin_regex=origin_regex,
    allow_credentials=credentials,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health():
    import torch

    result = {"status": "ok", "queue_size": 0}
    if torch.cuda.is_available():
        result.update(
            gpu_name=torch.cuda.get_device_name(0),
            gpu_memory_total=f"{torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB",
            cuda_version=torch.version.cuda,
        )
    return result


app.include_router(projects.router, prefix="/api")
app.include_router(segmentation.router, prefix="/api")
app.include_router(realtime_detection.router, prefix="/api")
