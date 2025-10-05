# Architecture du projet REC ENGINE

Ce document décrit l'architecture technique de l'API REC ENGINE : entités SQL, modules Python, flux de traitement, et gestion des modes stub vs production.

---

## 1. Schéma des entités SQL

```mermaid
erDiagram
    Clone {
        String id PK "UUID du clone"
        String name
        Text description
        DateTime created_at
    }

    Look {
        String id PK "UUID du look"
        String clone_id FK "Référence vers Clone"
        String name
        String decor_context
        String video_source_path
        String face_path
        String audio_path
    }

    Avatar {
        String id PK "UUID de l'avatar (Clone)"
        String name
        Text description
        String file_path
        DateTime created_at
    }

    Voice {
        String id PK "UUID de la voix"
        String clone_id FK "Référence vers Clone/Avatar"
        String language
        String[] emotions
    }

    Clone ||--o{ Look : has
    Clone ||--o{ Voice : has
```

* **Clone** et **Avatar** partagent la même table `clones` (un avatar est un clone racine).
* **Look** et **Voice** ont une clé étrangère sur `clone.id`.

---

## 2. Organisation des modules Python

```text
recai-back/
├── database/
│   ├── base.py           # Déclaration du Base SQLAlchemy
│   ├── session.py        # Engine, get_db, init_db
│   └── models/           # Définitions ORM (Clone, Look, Voice, etc.)
│       ├── clone.py
│       ├── look.py
│       └── voice.py

├── services/             # Logique métier
│   ├── avatar_service.py
│   ├── clone_service.py
│   ├── look_service.py
│   ├── tts_service.py    # Abstraction TTS stub vs Coqui
│   └── avatar_service.py

├── routers/              # Définition des endpoints FastAPI
│   ├── avatars.py
│   ├── clones.py
│   ├── looks.py
│   ├── voices.py
│   └── jobs.py

├── schemas/              # Pydantic models (requests & responses)
│   ├── avatar.py
│   ├── clone.py
│   ├── look.py
│   ├── voice.py
│   └── job.py

└── main.py               # Instanciation et configuration FastAPI
```

---

## 3. Flux de traitement

### 3.1 Création d’un clone (`/clone`)

```text
Client POST /clone → routers/clones.post_clone
  └─ collecte name, description, file
     └─ appelle services.clone_service.create_clone
        ├─ génère UUID, crée dossier racine
        ├─ écrit source.mp4
        ├─ insère Clone en base via SQLAlchemy
        └─ génère stubs face.png & voice-clone.mp3
  └─ renvoie clone_id
```

### 3.2 Création d’un look (`/avatars/{id}/looks`)

```text
Client POST /avatars/{avatar_id}/looks → routers/looks.post_look
  └─ collecte name, decor_context, file
     └─ appelle services.look_service.create_look
        ├─ génère UUID, crée répertoire looks/{look_id}
        ├─ écrit source.mp4
        ├─ insère Look en base
        ├─ stub face.png via avatar_service._stub_face_png
        └─ génère audio.mp3 stub via tts_service.synthesize
  └─ renvoie look_id
```

### 3.3 Création d’un avatar (`/avatar`)

```text
Client POST /avatar → routers/avatars.post_avatar
  └─ collecte name, description, file
     └─ appelle services.avatar_service.create_avatar
        ├─ génère UUID, crée dossier avatar/{id}
        ├─ écrit source.mp4
        ├─ insère Clone (avatar racine), Look stub, Voice stub en base
        ├─ stub face.png
        └─ stub voice-clone.mp3 via tts_service.submit_avatar_clone
  └─ renvoie avatar_id
```

---

## 4. Gestion stub vs production TTS

| Mode     | Variable          | Comportement                         |
| -------- | ----------------- | ------------------------------------ |
| **Stub** | `TTS_FAKE != "0"` |                                      |
|          |                   | \_fake\_synthesize → MP3 de zeros    |
|          |                   | \_fake\_progress → jobs en mémoire   |
| **Prod** | `TTS_FAKE = "0"`  |                                      |
|          | `TTS_MODEL`       | Utilisation de `TTS.api.TTS` (Coqui) |
|          |                   | \_real\_synthesize → vraie synthèse  |

* En CI/tests, `TTS_FAKE` = 1 par défaut pour rapidité.
* En production, on désactive le stub (`TTS_FAKE=0`) et on configure `TTS_MODEL`.

---

*Document auto-généré par ChatGPT dans le cadre du sprint.*
