"""Persistent projects backed by user-uploaded Gaussian PLY files."""

import hashlib
import json
import uuid
from datetime import UTC, datetime
from pathlib import Path

from backend.core.config import PROJECT_DIR


def _safe_id(project_id: str) -> str:
    if not project_id.isalnum() or len(project_id) > 64:
        raise ValueError("无效项目 ID")
    return project_id


def create_project(filename: str, temporary_path: Path, size: int) -> dict:
    project_id = uuid.uuid4().hex[:12]
    directory = PROJECT_DIR / project_id
    directory.mkdir(parents=True, exist_ok=False)
    target = directory / "scene.ply"
    temporary_path.replace(target)
    digest = hashlib.sha256()
    with target.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    data = {
        "task_id": project_id,
        "project_id": project_id,
        "filename": filename,
        "size": size,
        "status": "completed",
        "created_at": datetime.now(UTC).isoformat(),
        "source_ply_sha256": digest.hexdigest(),
        "output": {},
    }
    (directory / "project.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return data


def get_project(project_id: str) -> dict | None:
    path = PROJECT_DIR / _safe_id(project_id) / "project.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def get_project_ply(project_id: str) -> Path | None:
    path = PROJECT_DIR / _safe_id(project_id) / "scene.ply"
    return path if path.is_file() else None


def list_project_ids() -> list[str]:
    if not PROJECT_DIR.exists():
        return []
    return sorted(path.parent.name for path in PROJECT_DIR.glob("*/project.json"))
