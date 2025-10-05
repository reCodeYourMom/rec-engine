# API Reference

Ce document détaille tous les endpoints disponibles dans l'API REC ENGINE.

---

## Ressource: Avatars

| Route                               | Méthode | Description                            |
| ----------------------------------- | ------- | -------------------------------------- |
| `/avatar`                           | POST    | Créer un nouvel avatar                 |
| `/avatar/{avatar_id}`               | GET     | Récupérer les métadonnées d'un avatar  |
| `/avatar/{avatar_id}/preview/audio` | GET     | Obtenir l'audio de preview d'un avatar |
| `/avatar/{avatar_id}/preview/look`  | GET     | Obtenir l'image de preview d'un avatar |

### POST `/avatar`

**Request** (form-data):

```
name: string (required)
description: string (optional)
file: file (video/mp4, required)
```

**Response** (200 OK):

```json
{ "avatar_id": "<uuid>" }
```

**Champs**:

* `avatar_id` : UUID généré pour l'avatar.

**Erreurs possibles**:

* 400 Bad Request : données manquantes ou invalide.

---

### GET `/avatar/{avatar_id}`

**Response** (200 OK):

```json
{
  "avatar_id": "<uuid>",
  "name": "NomAvatar",
  "description": "DescriptionAvatar",
  "looks": [
    { "id": "<uuid>", "video_source_path": "...", "face_path": "...", "decor_context": "..." }
  ],
  "voices": [
    { "id": "<uuid>", "language": "fr", "emotions": ["neutral"] }
  ]
}
```

**Champs**:

* `avatar_id` : UUID.
* `name` : Nom donné à l'avatar.
* `description` : Texte descriptif.
* `looks` : Liste d'objets look (voir section Looks).
* `voices` : Liste d'objets voice (voir section Voices).

**Erreurs possibles**:

* 404 Not Found : avatar non trouvé.

---

### GET `/avatar/{avatar_id}/preview/audio`

**Response** (200 OK):

* Content-Type: `audio/mpeg`
* Corps: bytes du MP3 stub ou réel.

**Erreurs possibles**:

* 404 Not Found : si le fichier manquant.

---

### GET `/avatar/{avatar_id}/preview/look`

**Response** (200 OK):

* Content-Type: `image/png`
* Corps: bytes du PNG stub ou réel.

**Erreurs possibles**:

* 404 Not Found : si le fichier manquant.

---

## Ressource: Looks

| Route                            | Méthode | Description                    |
| -------------------------------- | ------- | ------------------------------ |
| `/avatars/{avatar_id}/looks`     | GET     | Lister les looks d'un avatar   |
| `/avatars/{avatar_id}/looks`     | POST    | Créer un look pour un avatar   |
| `/looks/{look_id}`               | DELETE  | Supprimer un look              |
| `/looks/{look_id}/preview/audio` | GET     | Obtenir aperçu audio d'un look |

### GET `/avatars/{avatar_id}/looks`

**Response** (200 OK):

```json
[
  { "id": "<uuid>", "clone_id": "<avatar_id>", "name": "Front view", "decor_context": "office", "video_source_path": "...", "face_path": "...", "audio_path": "..." }
]
```

**Erreurs possibles**:

* 404 Not Found : avatar inexistant.

---

### POST `/avatars/{avatar_id}/looks`

**Request** (form-data):

```
name: string (required)
decor_context: string (optional)
file: file (video/mp4, required)
```

**Response** (200 OK):

```json
{ "look_id": "<uuid>" }
```

**Champs**:

* `look_id`: UUID du look créé.

**Erreurs possibles**:

* 400 Bad Request : données manquantes ou invalides.
* 404 Not Found : avatar inexistant.

---

### DELETE `/looks/{look_id}`

**Response** (200 OK):

```json
{ "ok": true }
```

**Erreurs possibles**:

* 404 Not Found : look non trouvé.

---

### GET `/looks/{look_id}/preview/audio`

**Query Params**:

* `text` : texte à synthétiser (optionnel utilisateur, stub ignore)

**Response** (200 OK):

* Content-Type: `audio/mpeg`
* Corps: bytes du MP3.

**Erreurs possibles**:

* 404 Not Found : look non trouvé.

---

## Ressource: Clones

| Route                             | Méthode | Description                |
| --------------------------------- | ------- | -------------------------- |
| `/clone`                          | POST    | Créer un nouveau clone     |
| `/clone/{clone_id}`               | GET     | Récupérer infos d'un clone |
| `/clone/{clone_id}/preview/look`  | GET     | Preview look de clone      |
| `/clone/{clone_id}/preview/audio` | GET     | Preview audio de clone     |

### POST `/clone`

**Request** (form-data):

```
name: string (required)
description: string (optional)
file: file (video/mp4, required)
```

**Response** (200 OK):

```json
{ "clone_id": "<uuid>" }
```

**Erreurs possibles**:

* 400 Bad Request : données manquantes.

---

### GET `/clone/{clone_id}`

**Response** (200 OK):

```json
{
  "clone_id": "<uuid>",
  "name": "Foo",
  "description": "Bar",
  "created_at": "2025-07-10T12:00:00Z",
  "look_preview_url": "/clone/<uuid>/preview/look",
  "audio_preview_url": "/clone/<uuid>/preview/audio"
}
```

**Champs**:

* `clone_id`, `name`, `description`, `created_at` (timestamp UTC),
* `look_preview_url`, `audio_preview_url` : URLs relatives.

**Erreurs possibles**:

* 404 Not Found : clone non trouvé.

---

### GET `/clone/{clone_id}/preview/look`

**Response**: `image/png` stub ou réel.

**Erreurs possibles**:

* 404 Not Found : clone non trouvé ou fichier manquant.

---

### GET `/clone/{clone_id}/preview/audio`

**Response**: `audio/mpeg` stub ou réel.

**Erreurs possibles**:

* 404 Not Found : clone non trouvé ou fichier manquant.

---

## Ressource: Jobs

| Route              | Méthode | Description                                            |
| ------------------ | ------- | ------------------------------------------------------ |
| `/generate`        | POST    | Soumettre une génération (alias historique, 200 OK)    |
| `/jobs`            | POST    | Soumettre une génération (RESTful, 201 Created)        |
| `/status/{job_id}` | GET     | Statut (toujours 200, stub renvoie pending par défaut) |
| `/jobs/{job_id}`   | GET     | Statut strict (404 si job inconnu)                     |

### POST `/generate`

**Request** (JSON):

```json
{ "text": "Bonjour", "voice_id": "voice1" }
```

**Response** (200 OK):

```json
{ "job_id": "<uuid>" }
```

---

### POST `/jobs`

**Request** (JSON):

```json
{ "text": "Hello", "voice_id": "voice2" }
```

**Response** (201 Created):

```json
{ "job_id": "<uuid>" }
```

---

### GET `/status/{job_id}`

**Response** (200 OK):

```json
{ "status": "pending", "progress": 0.0 }
```

---

### GET `/jobs/{job_id}`

**Response** (200 OK):

```json
{ "status": "running", "progress": 0.5 }
```

**Erreurs possibles**:

* 404 Not Found : job inconnu.

---

### GET `/jobs/{job_id}/result`

Récupère le fichier MP3 généré une fois le job terminé.

**Response:**
- `200 OK` (audio/mpeg) si le job est completed
- `202 ACCEPTED` si le job n'est pas encore terminé
- `404 NOT FOUND` si le job n'existe pas

---

## Ressource: LoRA

| Route           | Méthode | Description                      |
| --------------- | ------- | -------------------------------- |
| `/lora/infer`   | POST    | Générer des embeddings LoRA      |

### POST `/lora/infer`

Génère des embeddings LoRA à partir d'un texte et d'un clone.

**Request** (JSON):

```json
{
  "text": "Texte à encoder en embeddings",
  "clone_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

**Response** (200 OK):

```json
{
  "clone_id": "123e4567-e89b-12d3-a456-426614174000",
  "embeddings": [0.123, -0.456, 0.789, ...]
}
```

**Champs**:

* `embeddings`: Vecteur de dimension 384 (sentence-transformers/all-MiniLM-L6-v2)
* Utilisés pour la synthèse vocale personnalisée

---

## Ressource: Voices

| Route                | Méthode | Description               |
| -------------------- | ------- | ------------------------- |
| `/voices`            | POST    | Créer une nouvelle voix   |
| `/voices/{voice_id}` | GET     | Récupérer infos d'une voix|

### POST `/voices`

Crée une nouvelle variante vocale pour un clone.

**Request** (JSON):

```json
{
  "clone_id": "123e4567-e89b-12d3-a456-426614174000",
  "language": "fr",
  "emotions": ["neutre", "joyeux", "sérieux"]
}
```

**Response** (200 OK):

```json
{
  "voice_id": "<uuid>"
}
```

---

## Health Check

### GET `/health`

Vérifie l'état de santé de l'API et de ses dépendances.

**Response** (200 OK):

```json
{
  "database": "ok",
  "avatars_dir": true,
  "clones_dir": true
}
```

**Champs**:

* `database`: "ok" si la connexion PostgreSQL fonctionne, "error" sinon
* `avatars_dir`: true si le répertoire d'avatars existe
* `clones_dir`: true si le répertoire de clones existe

---

## Exemples complets

### Flux Clone → LoRA → TTS

```bash
# 1. Créer un clone
CLONE_ID=$(curl -s -X POST http://localhost:8000/clone \
  -F "name=Demo Clone" \
  -F "description=Clone de démonstration" \
  -F "video_file=@video.mp4" \
  | jq -r '.clone_id')

echo "Clone créé: $CLONE_ID"

# 2. Vérifier le clone
curl http://localhost:8000/clone/$CLONE_ID | jq .

# 3. Télécharger les previews
curl http://localhost:8000/clone/$CLONE_ID/preview/look -o face.png
curl http://localhost:8000/clone/$CLONE_ID/preview/audio -o voice.mp3

# 4. Générer des embeddings LoRA
curl -X POST http://localhost:8000/lora/infer \
  -H "Content-Type: application/json" \
  -d "{\"text\": \"Bonjour, comment allez-vous?\", \"clone_id\": \"$CLONE_ID\"}" \
  | jq .

# 5. Synthétiser un audio via TTS
JOB_ID=$(curl -s -X POST http://localhost:8000/jobs \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour monde", "voice_id": "default"}' \
  | jq -r '.job_id')

echo "Job créé: $JOB_ID"

# 6. Vérifier le statut
curl http://localhost:8000/status/$JOB_ID | jq .

# 7. Télécharger le résultat
curl http://localhost:8000/jobs/$JOB_ID/result -o output.mp3
```

---

## Documentation interactive

**Swagger UI:** `http://localhost:8000/docs`

**ReDoc:** `http://localhost:8000/redoc`

---

**Dernière mise à jour:** 2025-10-05
**Version API:** 1.0.0
