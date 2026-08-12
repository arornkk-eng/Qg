"""Upload and serve Gaussian PLY projects."""

import tempfile
from pathlib import Path

from fastapi import APIRouter, HTTPException, UploadFile
from fastapi.responses import FileResponse

from backend.core.config import PROJECT_DIR
from backend.core.schemas import PlyUploadResponse
from backend.storage.project_store import create_project, get_project_ply, list_project_ids

router = APIRouter()
MAX_PLY_SIZE = 2 * 1024 * 1024 * 1024
CHUNK_SIZE = 1024 * 1024


@router.post("/projects", response_model=PlyUploadResponse)
async def upload_project(file: UploadFile):
    if not file.filename or not file.filename.lower().endswith(".ply"):
        raise HTTPException(status_code=400, detail="仅支持 .ply 格式的 Gaussian 模型")
    PROJECT_DIR.mkdir(parents=True, exist_ok=True)
    total = 0
    with tempfile.NamedTemporaryFile(dir=PROJECT_DIR, suffix=".upload", delete=False) as output:
        temporary = Path(output.name)
        try:
            while chunk := await file.read(CHUNK_SIZE):
                total += len(chunk)
                if total > MAX_PLY_SIZE:
                    raise HTTPException(status_code=413, detail="PLY 文件超过 2 GB")
                output.write(chunk)
        except Exception:
            temporary.unlink(missing_ok=True)
            raise
    if total == 0:
        temporary.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail="PLY 文件为空")
    project = create_project(file.filename, temporary, total)
    project_id = project["project_id"]
    return PlyUploadResponse(
        ply_id=project_id,
        filename=file.filename,
        size=total,
        url=f"/api/projects/{project_id}/scene.ply",
    )


@router.get("/projects")
async def list_projects():
    return {"project_ids": list_project_ids()}


@router.get("/projects/{project_id}/scene.ply")
async def download_project_ply(project_id: str):
    try:
        path = get_project_ply(project_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail="项目不存在") from exc
    if path is None:
        raise HTTPException(status_code=404, detail="项目不存在")
    return FileResponse(path, media_type="application/octet-stream", filename="scene.ply")
