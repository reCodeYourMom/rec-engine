# tests/test_looks.py
import io
import pytest
from fastapi.testclient import TestClient
from app.main import app
from config import settings
import shutil

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_storage(tmp_path, monkeypatch):
    # rediriger le dossier avatars vers un dossier temporaire
    tmp_avatars = tmp_path / "avatars"
    monkeypatch.setenv("AVATAR_DATA_PATH", str(tmp_avatars))
    # forcer le reload de settings
    from importlib import reload
    import config
    reload(config)
    yield
    # cleanup
    if tmp_avatars.exists():
        shutil.rmtree(tmp_avatars)

def create_avatar():
    files = {
        "name": (None, "TestAvatar"),
        "description": (None, "Desc"),
        "file": ("video.mp4", io.BytesIO(b"\x00\x00\x00\x01"), "video/mp4"),
    }
    r = client.post("/avatar", files=files)
    assert r.status_code == 200
    return r.json()["avatar_id"]

def test_list_looks_empty():
    avatar_id = create_avatar()
    r = client.get(f"/avatars/{avatar_id}/looks")
    assert r.status_code == 200
    assert r.json() == []


def test_create_look_and_files():
    avatar_id = create_avatar()
    data = {
        "name": (None, "Front view"),
        "decor_context": (None, "office"),
        "file": ("look.mp4", io.BytesIO(b"\x01\x02\x03"), "video/mp4"),
    }
    # créer un look
    r = client.post(f"/avatars/{avatar_id}/looks", files=data)
    assert r.status_code == 200
    look_id = r.json()["look_id"]

    # vérifier qu'on le retrouve via la liste
    r2 = client.get(f"/avatars/{avatar_id}/looks")
    looks = r2.json()
    assert len(looks) == 1
    assert looks[0]["id"] == look_id
    assert looks[0]["decor_context"] == "office"

    # vérifier que les fichiers sont sur le disque
    base = tmp_path = None  # on sait que storage est dans AVATAR_DATA_PATH
    import os
    root = settings.AVATAR_DATA_PATH
    src_path = os.path.join(root, avatar_id, "looks", look_id, "source.mp4")
    audio_path = os.path.join(root, avatar_id, "looks", look_id, "audio.mp3")
    assert os.path.exists(src_path)
    assert os.path.exists(audio_path)


def test_delete_look():
    avatar_id = create_avatar()
    # créer un look
    r = client.post(f"/avatars/{avatar_id}/looks", files={
        "name": (None, "Side"),
        "decor_context": (None, "studio"),
        "file": ("l.mp4", io.BytesIO(b"\xff"), "video/mp4"),
    })
    look_id = r.json()["look_id"]

    # suppression
    r2 = client.delete(f"/looks/{look_id}")
    assert r2.status_code == 200

    # plus rien dans la liste
    r3 = client.get(f"/avatars/{avatar_id}/looks")
    assert r3.json() == []


def test_preview_look_audio():
    avatar_id = create_avatar()
    # créer un look
    r = client.post(f"/avatars/{avatar_id}/looks", files={
        "name": (None, "Test"),
        "decor_context": (None, ""),
        "file": ("video.mp4", io.BytesIO(b"\x00\x11\x22"), "video/mp4"),
    })
    look_id = r.json()["look_id"]

    # récupérer l'aperçu audio
    r2 = client.get(f"/looks/{look_id}/preview/audio?text=hello")
    assert r2.status_code == 200
    assert r2.headers["content-type"] == "audio/mpeg"
    assert r2.content.startswith(b"\x00")
