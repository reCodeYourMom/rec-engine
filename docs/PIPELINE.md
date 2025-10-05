# REC ENGINE - Pipeline Technique

Documentation détaillée du flux complet : **Clone → LoRA → TTS → Vidéo**

---

## Table des matières

1. [Vue d'ensemble](#vue-densemble)
2. [Étape 1 : Clone Engine](#étape-1--clone-engine)
3. [Étape 2 : LoRA Fine-tuning & Inference](#étape-2--lora-fine-tuning--inference)
4. [Étape 3 : TTS Synthesis](#étape-3--tts-synthesis)
5. [Étape 4 : Video Generation (Future)](#étape-4--video-generation-future)
6. [Architecture des données](#architecture-des-données)
7. [Flux E2E automatisé](#flux-e2e-automatisé)

---

## Vue d'ensemble

REC ENGINE est une plateforme modulaire permettant de créer des avatars numériques personnalisés avec clonage vocal et vidéo. Le pipeline complet se décompose en 4 étapes principales :

```
┌─────────────────┐      ┌──────────────┐      ┌─────────────┐      ┌──────────────┐
│ 1. Clone Engine │  →   │ 2. LoRA      │  →   │ 3. TTS      │  →   │ 4. Video Gen │
│                 │      │    Inference │      │    Synthesis│      │   (Future)   │
│ Upload vidéo HD │      │ Embeddings   │      │ Audio MP3   │      │ Vidéo finale │
└─────────────────┘      └──────────────┘      └─────────────┘      └──────────────┘
```

---

## Étape 1 : Clone Engine

### Objectif

Créer un clone numérique à partir d'une vidéo HD source (≥2 minutes recommandé).

### Input

- **Vidéo source** : Fichier MP4 HD
  - Durée : ≥2 min (plus c'est long, meilleur est le clone)
  - Résolution : 720p minimum, 1080p recommandé
  - Conditions : Bonne lumière, face visible, peu de mouvements brusques

### Processus

```python
# Pseudo-code du processus
def create_clone(video_file):
    clone_id = generate_uuid()
    clone_dir = f"data/clones/{clone_id}/"

    # 1. Sauvegarde de la vidéo source
    save_file(video_file, f"{clone_dir}/source.mp4")

    # 2. Extraction du look (face.png)
    face_image = extract_face_from_video(video_file)
    save_image(face_image, f"{clone_dir}/face.png")

    # 3. Extraction audio pour clonage vocal
    audio = extract_audio(video_file)
    voice_embedding = generate_voice_embedding(audio)
    save_audio(voice_embedding, f"{clone_dir}/voice-clone.mp3")

    # 4. Persistance en base
    db.insert(Clone(id=clone_id, name=name, ...))

    return clone_id
```

### Output

- **Clone ID** : UUID unique
- **Fichiers générés** :
  - `source.mp4` : Vidéo originale
  - `face.png` : Image du visage extrait (stub: 1x1 pixel pour MVP)
  - `voice-clone.mp3` : Embedding vocal (stub: fichier vide pour MVP)
- **Enregistrement DB** : Table `clones`

### API

```bash
curl -X POST http://localhost:8000/clone \
  -F "name=Mon Clone" \
  -F "description=Clone de démonstration" \
  -F "video_file=@source_video.mp4"
```

---

## Étape 2 : LoRA Fine-tuning & Inference

### Objectif

Générer des embeddings personnalisés à partir d'un texte et d'un clone, permettant une synthèse vocale adaptée au clone.

### Contexte technique

**LoRA (Low-Rank Adaptation)** est une technique de fine-tuning qui permet d'adapter un modèle pré-entraîné à une personne spécifique sans re-entraîner tout le modèle.

**Modèle utilisé** : `sentence-transformers/all-MiniLM-L6-v2`
- Dimension des embeddings : 384
- Taille : ~90 MB
- Performance : Rapide, adapté pour le temps réel

### Processus

```python
# Pseudo-code
def infer_lora(text, clone_id):
    # 1. Charger le modèle LoRA fine-tuné pour ce clone
    model = load_lora_model(clone_id)  # ou modèle base si pas fine-tuné

    # 2. Encoder le texte en embeddings
    embeddings = model.encode(text)  # vecteur de 384 dimensions

    # 3. Appliquer les adaptations spécifiques au clone
    personalized_embeddings = apply_clone_adaptation(embeddings, clone_id)

    return personalized_embeddings
```

### Input

- **Texte** : String à encoder
- **Clone ID** : UUID du clone

### Output

- **Embeddings** : Liste de 384 float
- Ces embeddings seront utilisés par le TTS pour synthétiser la voix du clone

### API

```bash
curl -X POST http://localhost:8000/lora/infer \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Bonjour, comment allez-vous?",
    "clone_id": "123e4567-e89b-12d3-a456-426614174000"
  }'
```

### Fine-tuning (Production)

```python
# Processus de fine-tuning (exécuté offline)
def fine_tune_lora(clone_id):
    # 1. Récupérer l'audio du clone
    audio_path = f"data/clones/{clone_id}/source.mp4"

    # 2. Extraire les features audio
    voice_features = extract_voice_features(audio_path)

    # 3. Fine-tuner le modèle LoRA
    model = load_base_model()
    lora_adapter = train_lora_adapter(
        model=model,
        training_data=voice_features,
        epochs=10,
        learning_rate=1e-4
    )

    # 4. Sauvegarder l'adaptateur
    save_model(lora_adapter, f"models/lora/{clone_id}/v0.1/")
```

---

## Étape 3 : TTS Synthesis

### Objectif

Synthétiser un audio MP3 à partir d'un texte, avec ou sans personnalisation via les embeddings LoRA.

### Modes de fonctionnement

1. **Mode Stub** (MVP actuel) :
   - Variable d'environnement : `TTS_FAKE=1`
   - Génère un fichier MP3 vide de 1 Ko
   - Progression simulée (0.5 → 1.0)
   - Utilisé pour les tests et la CI

2. **Mode Production** (à venir) :
   - Variable d'environnement : `TTS_FAKE=0`
   - Utilise Coqui-TTS
   - Synthèse vocale réelle avec les embeddings LoRA

### Processus (Mode Production)

```python
# Pseudo-code
def synthesize_tts(text, voice_id, lora_embeddings=None):
    # 1. Charger le modèle TTS
    tts_model = load_tts_model("tts_models/fr/mai/tacotron2-DDC")

    # 2. Optionnel: Appliquer les embeddings LoRA
    if lora_embeddings:
        tts_model.set_speaker_embedding(lora_embeddings)

    # 3. Synthétiser l'audio
    audio_waveform = tts_model.tts(text)

    # 4. Encoder en MP3
    mp3_bytes = encode_to_mp3(audio_waveform)

    # 5. Sauvegarder
    output_path = f"temp/tts_jobs/{job_id}.mp3"
    save_audio(mp3_bytes, output_path)

    return output_path
```

### Architecture Job

Le TTS utilise un système de **jobs asynchrones** :

```python
# Structure d'un job
@dataclass
class Job:
    job_id: str                  # UUID
    status: str                  # "pending", "running", "completed", "failed"
    progress: float              # 0.0 à 1.0
    meta: dict                   # {"text": "...", "voice_id": "..."}
```

**Workflow** :
1. Client soumet un job via `POST /jobs`
2. API retourne `job_id`
3. Client poll `GET /status/{job_id}` pour vérifier la progression
4. Une fois `status == "completed"`, client récupère le MP3 via `GET /jobs/{job_id}/result`

### API

```bash
# 1. Soumettre un job
JOB_ID=$(curl -s -X POST http://localhost:8000/jobs \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour monde", "voice_id": "default"}' \
  | jq -r '.job_id')

# 2. Vérifier le statut
curl http://localhost:8000/status/$JOB_ID

# 3. Télécharger le résultat
curl http://localhost:8000/jobs/$JOB_ID/result -o output.mp3
```

---

## Étape 4 : Video Generation (Future)

### Objectif

Générer une vidéo finale combinant :
- Le look du clone (face.png)
- L'audio synthétisé (TTS)
- La synchronisation labiale (lip-sync)

### Technologies envisagées

- **Wav2Lip** : Synchronisation labiale
- **Thin-Plate Spline Motion Model** : Animation du visage
- **First Order Motion Model** : Transfer de mouvement

### Processus (Future)

```python
def generate_video(clone_id, script_id, output_path):
    # 1. Récupérer les assets
    face_image = load_image(f"data/clones/{clone_id}/face.png")
    audio_file = load_audio(f"data/scripts/{script_id}/audio.mp3")

    # 2. Synchronisation labiale
    lip_sync_frames = wav2lip.generate(face_image, audio_file)

    # 3. Ajout d'expressions et mouvements
    animated_frames = animate_face(lip_sync_frames, expressions="neutral")

    # 4. Encodage vidéo final
    video = encode_video(animated_frames, audio_file, output_path)

    return video
```

---

## Architecture des données

### Structure des fichiers

```
data/
├── clones/
│   └── {clone_id}/
│       ├── source.mp4         # Vidéo originale
│       ├── face.png           # Image du visage
│       └── voice-clone.mp3    # Embedding vocal
├── avatars/
│   └── {avatar_id}/
│       └── ...                # Legacy, à migrer vers clones
└── models/
    └── lora/
        └── {clone_id}/
            └── v{version}/
                ├── adapter_model.bin
                └── config.json
```

### Base de données

```sql
-- Table principale des clones
CREATE TABLE clones (
    id VARCHAR PRIMARY KEY,
    name VARCHAR NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Variantes visuelles (looks)
CREATE TABLE looks (
    id VARCHAR PRIMARY KEY,
    clone_id VARCHAR REFERENCES clones(id) ON DELETE CASCADE,
    name VARCHAR NOT NULL,
    decor_context TEXT,
    video_source_path VARCHAR,
    face_path VARCHAR,
    audio_path VARCHAR,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Variantes vocales
CREATE TABLE voices (
    id VARCHAR PRIMARY KEY,
    clone_id VARCHAR REFERENCES clones(id) ON DELETE CASCADE,
    language VARCHAR NOT NULL DEFAULT 'fr',
    emotions JSON,
    model_path VARCHAR,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Scripts à synthétiser
CREATE TABLE scripts (
    id VARCHAR PRIMARY KEY,
    clone_id VARCHAR REFERENCES clones(id),
    content TEXT NOT NULL,
    duration_estimate FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Projets vidéo
CREATE TABLE video_projects (
    id VARCHAR PRIMARY KEY,
    clone_id VARCHAR REFERENCES clones(id),
    look_id VARCHAR REFERENCES looks(id),
    voice_id VARCHAR REFERENCES voices(id),
    script_id VARCHAR REFERENCES scripts(id),
    status VARCHAR NOT NULL DEFAULT 'pending',
    output_path VARCHAR,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

---

## Flux E2E automatisé

### Script Bash complet

```bash
#!/bin/bash
set -e

API_URL="http://localhost:8000"

echo "🚀 Démo REC ENGINE - Pipeline complet"

# 1. Créer un clone
echo "📹 Étape 1/4: Création du clone..."
CLONE_ID=$(curl -s -X POST $API_URL/clone \
  -F "name=Demo Clone" \
  -F "description=Clone de démonstration E2E" \
  -F "video_file=@data/demo_video.mp4" \
  | jq -r '.clone_id')
echo "✅ Clone créé: $CLONE_ID"

# 2. Vérifier le clone
echo "🔍 Vérification du clone..."
curl -s $API_URL/clone/$CLONE_ID | jq .

# 3. Télécharger les previews
echo "📥 Téléchargement des previews..."
curl -s $API_URL/clone/$CLONE_ID/preview/look -o output/face.png
curl -s $API_URL/clone/$CLONE_ID/preview/audio -o output/voice.mp3
echo "✅ Previews téléchargés"

# 4. Générer des embeddings LoRA
echo "🧠 Étape 2/4: Génération des embeddings LoRA..."
curl -s -X POST $API_URL/lora/infer \
  -H "Content-Type: application/json" \
  -d "{\"text\": \"Bonjour, bienvenue dans REC ENGINE.\", \"clone_id\": \"$CLONE_ID\"}" \
  | jq . > output/embeddings.json
echo "✅ Embeddings générés"

# 5. Synthétiser un audio
echo "🎤 Étape 3/4: Synthèse vocale TTS..."
JOB_ID=$(curl -s -X POST $API_URL/jobs \
  -H "Content-Type: application/json" \
  -d '{"text": "Ceci est un test de synthèse vocale avec REC ENGINE.", "voice_id": "default"}' \
  | jq -r '.job_id')
echo "✅ Job TTS créé: $JOB_ID"

# 6. Attendre la complétion
echo "⏳ Attente de la complétion du job..."
while true; do
    STATUS=$(curl -s $API_URL/status/$JOB_ID | jq -r '.status')
    PROGRESS=$(curl -s $API_URL/status/$JOB_ID | jq -r '.progress')
    echo "  Status: $STATUS | Progress: $PROGRESS"

    if [ "$STATUS" = "completed" ]; then
        break
    fi
    sleep 1
done
echo "✅ Job complété"

# 7. Télécharger le résultat
echo "📥 Téléchargement de l'audio synthétisé..."
curl -s $API_URL/jobs/$JOB_ID/result -o output/synthesized.mp3
echo "✅ Audio téléchargé: output/synthesized.mp3"

# 8. Génération vidéo (Future)
echo "🎬 Étape 4/4: Génération vidéo (à venir)..."
echo "⚠️  Fonctionnalité non encore implémentée"

echo ""
echo "✨ Pipeline complet terminé !"
echo "📁 Résultats dans le dossier output/"
```

### Utilisation

```bash
chmod +x scripts/demo_pipeline.sh
./scripts/demo_pipeline.sh
```

---

## Performance & Optimisation

### Temps d'exécution estimés

| Étape | Temps (Stub) | Temps (Production estimé) |
|-------|--------------|---------------------------|
| Clone création | ~1s | ~5-10s (extraction face/audio) |
| LoRA inference | ~100ms | ~500ms |
| TTS synthesis | ~2s | ~5-15s (selon longueur texte) |
| Video generation | N/A | ~30-60s |
| **Total** | ~3-4s | ~40-85s |

### Optimisations futures

1. **Cache des modèles** : Garder les modèles LoRA en mémoire
2. **GPU** : Utiliser CUDA pour accélérer LoRA et TTS
3. **Queue distribuée** : Celery/RabbitMQ pour jobs TTS
4. **CDN** : Servir les assets statiques via CDN

---

**Dernière mise à jour:** 2025-10-05
**Version:** 1.0.0
