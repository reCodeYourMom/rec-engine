import uuid
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from app.main import app
import config

client = TestClient(app)

@pytest.fixture(autouse=True)
def isolate(tmp_path, monkeypatch):
    monkeypatch.setenv("CLONE_DATA_PATH", str(tmp_path / "clones"))
    # Reload settings to pick up the new env var
    from importlib import reload
    import config
    reload(config)
    yield

def test_full_cycle_clone():
    # 1) POST
    resp = client.post(
        "/clone",
        data={"name": "Foo", "description": "Bar"},
        files={"video_file": ("vid.mp4", b"\x00\x01", "video/mp4")},
    )
    assert resp.status_code == 200
    cid = resp.json()["clone_id"]
    uuid.UUID(cid)

    # 2) GET info
    info = client.get(f"/clone/{cid}").json()
    assert info["clone_id"] == cid
    assert info["name"] == "Foo"
    assert info["description"] == "Bar"
    assert "look_preview_url" in info and "audio_preview_url" in info

    # 3) previews
    r1 = client.get(f"/clone/{cid}/preview/look")
    assert r1.status_code == 200 and r1.headers["content-type"] == "image/png"
    r2 = client.get(f"/clone/{cid}/preview/audio")
    assert r2.status_code == 200 and r2.headers["content-type"] == "audio/mpeg"

    # 4) disques
    root = Path(config.settings.CLONE_DATA_PATH) / cid
    assert (root / "source.mp4").exists()
    assert (root / "face.png").exists()
    assert (root / "voice-clone.mp3").exists()
