import io

from fastapi.testclient import TestClient

from backend.api import projects
from backend.main import app
from backend.storage import project_store


def test_upload_registers_project_and_serves_ply(tmp_path, monkeypatch):
    monkeypatch.setattr(projects, "PROJECT_DIR", tmp_path)
    monkeypatch.setattr(project_store, "PROJECT_DIR", tmp_path)
    payload = b"ply\nformat ascii 1.0\nelement vertex 0\nend_header\n"

    with TestClient(app) as client:
        response = client.post(
            "/api/projects", files={"file": ("scene.ply", io.BytesIO(payload), "application/octet-stream")}
        )
        assert response.status_code == 200
        result = response.json()
        assert result["filename"] == "scene.ply"
        assert result["url"].endswith("/scene.ply")
        project_id = result["ply_id"]
        assert project_store.get_project(project_id)["status"] == "completed"
        assert client.get(result["url"]).content == payload


def test_upload_rejects_non_ply(tmp_path, monkeypatch):
    monkeypatch.setattr(projects, "PROJECT_DIR", tmp_path)
    monkeypatch.setattr(project_store, "PROJECT_DIR", tmp_path)
    with TestClient(app) as client:
        response = client.post(
            "/api/projects", files={"file": ("scene.obj", io.BytesIO(b"v 0 0 0"), "text/plain")}
        )
    assert response.status_code == 400
