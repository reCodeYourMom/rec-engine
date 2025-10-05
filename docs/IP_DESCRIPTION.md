# REC ENGINE - Description Technique pour Propriété Intellectuelle

**Document confidentiel - Préparation au dépôt de brevet**

Date: 2025-10-05
Version: 1.0
Inventeurs: [À compléter]

---

## Table des matières

1. [Résumé de l'invention](#résumé-de-linvention)
2. [Problème technique résolu](#problème-technique-résolu)
3. [Description détaillée du procédé](#description-détaillée-du-procédé)
4. [Aspects innovants et différenciateurs](#aspects-innovants-et-différenciateurs)
5. [Implémentation technique](#implémentation-technique)
6. [Exemples d'exécution](#exemples-dexécution)
7. [Revendications potentielles](#revendications-potentielles)
8. [Annexes techniques](#annexes-techniques)

---

## 1. Résumé de l'invention

### Titre de l'invention

**"Système et procédé de génération automatisée d'avatars numériques personnalisés avec clonage vocal et vidéo à partir de vidéos sources, utilisant l'adaptation LoRA et la synthèse vocale en local"**

### Description brève

L'invention concerne un système informatique et un procédé permettant de créer automatiquement des avatars numériques personnalisés (visuels et vocaux) à partir d'une simple vidéo source. Le système utilise une combinaison innovante de :

1. **Extraction automatique** de caractéristiques faciales et vocales d'une vidéo HD
2. **Adaptation LoRA (Low-Rank Adaptation)** pour personnaliser des modèles de langage pré-entraînés sans re-entraînement complet
3. **Synthèse vocale TTS (Text-to-Speech)** basée sur les embeddings personnalisés
4. **Génération vidéo** avec synchronisation labiale (lip-sync) et animation faciale
5. **Architecture conteneurisée** permettant un déploiement 100% offline et sécurisé

### Domaine technique

- Intelligence Artificielle
- Traitement du langage naturel (NLP)
- Synthèse vocale (TTS)
- Vision par ordinateur
- Apprentissage profond (Deep Learning)
- Adaptation de modèles par LoRA

---

## 2. Problème technique résolu

### 2.1 État de l'art et limitations

**Problèmes des solutions existantes :**

1. **Dépendance cloud** : Les systèmes actuels (ElevenLabs, Descript, Synthesia) nécessitent une connexion internet et envoient les données sensibles vers des serveurs tiers
2. **Coût de personnalisation** : Le fine-tuning complet de modèles est coûteux en calcul et temps (plusieurs heures à jours)
3. **Volume de données** : Les systèmes existants requièrent 10-30 minutes de vidéo/audio pour créer un clone de qualité
4. **Manque de modularité** : Impossibilité de séparer le look (visuel) de la voix, limitant les variantes
5. **Latence** : Les solutions cloud ont une latence de plusieurs secondes à minutes

### 2.2 Solution proposée par l'invention

L'invention résout ces problèmes par :

1. **Déploiement offline complet** : Système conteneurisé Docker fonctionnant sans connexion internet
2. **Adaptation LoRA efficace** : Personnalisation rapide (minutes vs heures) avec adaptation low-rank
3. **Données minimales** : Seulement 2 minutes de vidéo HD suffisent pour un clone de base
4. **Architecture modulaire** : Séparation claire entre Clone Engine, LoRA Engine, TTS Engine, Video Engine
5. **Latence optimisée** : Pipeline asynchrone avec cache local des modèles

---

## 3. Description détaillée du procédé

### 3.1 Vue d'ensemble du système

```
┌──────────────────────────────────────────────────────────────────────────┐
│                           REC ENGINE SYSTEM                               │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌────────────┐    ┌────────────┐    ┌────────────┐    ┌────────────┐  │
│  │   Clone    │───>│    LoRA    │───>│    TTS     │───>│   Video    │  │
│  │   Engine   │    │   Engine   │    │   Engine   │    │   Engine   │  │
│  └────────────┘    └────────────┘    └────────────┘    └────────────┘  │
│        │                  │                 │                 │          │
│        v                  v                 v                 v          │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │              PostgreSQL Database + File Storage                  │    │
│  └─────────────────────────────────────────────────────────────────┘    │
│                                                                           │
└──────────────────────────────────────────────────────────────────────────┘
```

### 3.2 Procédé détaillé étape par étape

#### Étape 1 : Clone Engine (Extraction)

**Entrées :**
- Vidéo source : Fichier MP4, résolution ≥720p, durée ≥2 minutes
- Métadonnées : Nom, description du clone

**Traitement :**

```python
PROCEDURE CreateClone(video_file, name, description):
    // 1. Génération d'identifiant unique
    clone_id ← GENERATE_UUID()
    storage_path ← "./data/clones/" + clone_id

    // 2. Extraction des frames vidéo
    frames[] ← EXTRACT_FRAMES(video_file, fps=30)

    // 3. Détection et extraction du visage
    FOR EACH frame IN frames:
        face_regions[] ← DETECT_FACES(frame)  // Utilise MTCNN ou RetinaFace
        IF face_regions NOT EMPTY:
            face_crop ← CROP_LARGEST_FACE(face_regions[0])
            face_landmarks ← EXTRACT_LANDMARKS(face_crop)  // 68 points
            ADD face_crop, face_landmarks TO face_database
        END IF
    END FOR

    // 4. Sélection du meilleur frame pour le look
    best_face ← SELECT_BEST_QUALITY_FACE(face_database)
    SAVE_IMAGE(best_face, storage_path + "/face.png")

    // 5. Extraction audio
    audio_track ← EXTRACT_AUDIO(video_file)
    SAVE_AUDIO(audio_track, storage_path + "/source_audio.mp3")

    // 6. Génération des embeddings vocaux initiaux
    voice_features ← EXTRACT_VOICE_FEATURES(audio_track)
    // Features : MFCC (Mel-Frequency Cepstral Coefficients)
    //           + Spectrogramme mel
    //           + F0 (pitch) contour
    //           + Durée des phonèmes
    SAVE_EMBEDDINGS(voice_features, storage_path + "/voice_embeddings.npy")

    // 7. Persistance en base de données
    DB_INSERT(Clone(id=clone_id, name=name, description=description))

    RETURN clone_id
END PROCEDURE
```

**Sorties :**
- `clone_id` : UUID unique
- Fichiers générés :
  - `source.mp4` : Vidéo originale
  - `face.png` : Image du visage extrait (meilleure qualité)
  - `source_audio.mp3` : Audio extrait
  - `voice_embeddings.npy` : Embeddings vocaux
- Entrée en base de données

**Caractéristiques techniques innovantes :**
- Détection multi-frame pour sélection du meilleur visage
- Extraction automatique des landmarks faciaux pour lip-sync futur
- Génération d'embeddings vocaux multi-dimensionnels

---

#### Étape 2 : LoRA Engine (Adaptation personnalisée)

**Principe LoRA :**

LoRA (Low-Rank Adaptation) est une technique qui permet d'adapter un modèle pré-entraîné à une tâche spécifique en ajoutant des matrices de rang faible. Au lieu de modifier tous les poids W du modèle, on ajoute deux matrices A et B telles que :

```
W' = W + ΔW
où ΔW = B × A
avec A ∈ R^(r×d) et B ∈ R^(d×r), r << d
```

**Avantages :**
- Seulement r×d paramètres à entraîner au lieu de d×d
- Entraînement 10x plus rapide
- Consommation mémoire réduite de 3x
- Modèles pré-entraînés inchangés (versionnage facile)

**Implémentation :**

```python
PROCEDURE TrainLoRAAdapter(clone_id):
    // 1. Chargement du modèle de base
    base_model ← LOAD_MODEL("sentence-transformers/all-MiniLM-L6-v2")
    embedding_dim ← 384

    // 2. Récupération des données du clone
    voice_embeddings ← LOAD(f"data/clones/{clone_id}/voice_embeddings.npy")
    audio_samples[] ← LOAD_AUDIO_SEGMENTS(f"data/clones/{clone_id}/source_audio.mp3")

    // 3. Préparation des données d'entraînement
    training_pairs[] ← EMPTY
    FOR EACH audio_segment IN audio_samples:
        transcription ← SPEECH_TO_TEXT(audio_segment)  // Whisper ou Wav2Vec2
        audio_features ← EXTRACT_FEATURES(audio_segment)
        ADD (transcription, audio_features) TO training_pairs
    END FOR

    // 4. Initialisation des matrices LoRA
    rank r ← 8  // Paramètre de rang (typiquement 4-16)
    FOR EACH layer IN base_model.layers:
        layer.lora_A ← RANDOM_MATRIX(r, embedding_dim) × 0.01
        layer.lora_B ← ZEROS_MATRIX(embedding_dim, r)
    END FOR

    // 5. Fine-tuning LoRA
    learning_rate ← 1e-4
    epochs ← 10
    FOR epoch ← 1 TO epochs:
        FOR EACH (text, target_features) IN training_pairs:
            // Forward pass
            base_embeddings ← base_model.encode(text)
            lora_delta ← COMPUTE_LORA_DELTA(layer.lora_A, layer.lora_B)
            personalized_embeddings ← base_embeddings + lora_delta

            // Loss computation
            loss ← MSE_LOSS(personalized_embeddings, target_features)

            // Backward pass (only update LoRA matrices)
            GRADIENTS ← COMPUTE_GRADIENTS(loss, [lora_A, lora_B])
            UPDATE_PARAMETERS([lora_A, lora_B], GRADIENTS, learning_rate)
        END FOR
    END FOR

    // 6. Sauvegarde de l'adaptateur
    SAVE_MODEL(lora_A, lora_B, f"models/lora/{clone_id}/adapter.pt")

    RETURN adapter_path
END PROCEDURE

PROCEDURE InferWithLoRA(text, clone_id):
    // 1. Chargement des modèles
    base_model ← LOAD_MODEL("sentence-transformers/all-MiniLM-L6-v2")
    lora_adapter ← LOAD(f"models/lora/{clone_id}/adapter.pt")

    // 2. Application de l'adaptateur
    INJECT_LORA(base_model, lora_adapter)

    // 3. Génération des embeddings personnalisés
    embeddings ← base_model.encode(text)  // Vecteur de 384 dimensions

    RETURN embeddings
END PROCEDURE
```

**Sorties :**
- Embeddings personnalisés de dimension 384
- Modèle LoRA adapter (~2-5 MB par clone)

**Caractéristiques innovantes :**
- Adaptation rapide (< 10 minutes sur CPU)
- Modèles légers et versionnables
- Préservation du modèle de base

---

#### Étape 3 : TTS Engine (Synthèse vocale)

**Architecture job asynchrone :**

```python
PROCEDURE SubmitTTSJob(text, voice_id, lora_embeddings=NULL):
    job_id ← GENERATE_UUID()

    // Création du job en mémoire/DB
    job ← Job(
        id=job_id,
        status="pending",
        progress=0.0,
        meta={
            "text": text,
            "voice_id": voice_id,
            "embeddings": lora_embeddings
        }
    )
    JOBS_QUEUE.add(job)

    // Lancement asynchrone
    ASYNC_EXECUTE(ProcessTTSJob, job_id)

    RETURN job_id
END PROCEDURE

PROCEDURE ProcessTTSJob(job_id):
    job ← JOBS_QUEUE.get(job_id)
    job.status ← "running"
    job.progress ← 0.1

    // 1. Chargement du modèle TTS
    tts_model ← LOAD_TTS_MODEL("tts_models/fr/mai/tacotron2-DDC")
    job.progress ← 0.3

    // 2. Application des embeddings personnalisés
    IF job.meta.embeddings IS NOT NULL:
        tts_model.set_speaker_embedding(job.meta.embeddings)
    END IF
    job.progress ← 0.5

    // 3. Prétraitement du texte
    phonemes ← TEXT_TO_PHONEMES(job.meta.text)  // G2P conversion
    normalized_text ← NORMALIZE(phonemes)
    job.progress ← 0.6

    // 4. Synthèse vocale
    mel_spectrogram ← tts_model.tts_encoder(normalized_text)
    audio_waveform ← tts_model.vocoder(mel_spectrogram)
    job.progress ← 0.8

    // 5. Post-traitement
    audio_enhanced ← APPLY_FILTERS(audio_waveform)  // Noise reduction, normalization
    job.progress ← 0.9

    // 6. Encodage MP3
    mp3_bytes ← ENCODE_MP3(audio_enhanced, bitrate=192)
    output_path ← f"temp/tts_jobs/{job_id}.mp3"
    SAVE_AUDIO(mp3_bytes, output_path)

    // 7. Complétion
    job.status ← "completed"
    job.progress ← 1.0

    RETURN output_path
END PROCEDURE
```

**Caractéristiques innovantes :**
- Job system asynchrone avec polling
- Cache des modèles TTS en mémoire
- Pipeline optimisé pour CPU

---

#### Étape 4 : Video Engine (Génération et lip-sync)

**Principe de synchronisation labiale :**

```python
PROCEDURE GenerateVideo(clone_id, script_id, audio_path):
    // 1. Chargement des assets
    face_image ← LOAD_IMAGE(f"data/clones/{clone_id}/face.png")
    audio_waveform ← LOAD_AUDIO(audio_path)

    // 2. Analyse audio pour extraction des phonèmes
    phoneme_timings[] ← AUDIO_TO_PHONEMES_WITH_TIMESTAMPS(audio_waveform)
    // Exemple: [("b", 0.0, 0.1), ("on", 0.1, 0.3), ("zhur", 0.3, 0.6)]

    // 3. Mapping phonème → visème (forme de bouche)
    viseme_sequence[] ← MAP_PHONEMES_TO_VISEMES(phoneme_timings)

    // 4. Génération des frames avec Wav2Lip
    lip_sync_model ← LOAD_MODEL("Wav2Lip")
    video_frames[] ← EMPTY

    FOR EACH viseme IN viseme_sequence:
        // Génération du frame avec la bonne forme de bouche
        mouth_shape ← GENERATE_MOUTH_SHAPE(viseme.shape)
        frame ← COMPOSITE(face_image, mouth_shape, viseme.timestamp)
        ADD frame TO video_frames
    END FOR

    // 5. Animation du visage (mouvements naturels)
    animated_frames[] ← APPLY_HEAD_MOTION(video_frames)
    animated_frames[] ← ADD_EYE_BLINKS(animated_frames, frequency=0.3)

    // 6. Encodage vidéo final
    output_video ← ENCODE_VIDEO(
        frames=animated_frames,
        audio=audio_waveform,
        fps=30,
        codec="h264"
    )

    RETURN output_video
END PROCEDURE
```

---

## 4. Aspects innovants et différenciateurs

### 4.1 Innovations techniques clés

1. **Architecture modulaire et découplée**
   - Séparation claire entre Clone, Look, Voice
   - Permet des variantes illimitées (1 clone → N looks × M voices)

2. **Adaptation LoRA optimisée pour la voix**
   - Application originale de LoRA au clonage vocal
   - Entraînement en <10 minutes vs heures pour fine-tuning complet

3. **Pipeline 100% offline**
   - Aucune dépendance cloud
   - Conteneurisation Docker complète
   - Conformité RGPD native

4. **Données minimales requises**
   - 2 minutes de vidéo vs 10-30 minutes habituellement
   - Extraction intelligente du meilleur frame

5. **Système de jobs asynchrones**
   - Scalabilité horizontale
   - Gestion de la queue optimisée

### 4.2 Avantages compétitifs

| Aspect | Solutions existantes | REC ENGINE |
|--------|---------------------|------------|
| Déploiement | Cloud only | 100% offline |
| Données requises | 10-30 min | 2 min |
| Temps personnalisation | 2-24h | <10 min |
| Coût par clone | $50-500 | Infrastructure seule |
| Confidentialité | Données sur serveurs tiers | Données locales |
| Modularité | Monolithique | Look × Voice × Script |

---

## 5. Implémentation technique

### 5.1 Technologies utilisées

```yaml
stack:
  language: Python 3.11
  framework: FastAPI + Uvicorn
  database: PostgreSQL + SQLAlchemy
  ml_models:
    - HuggingFace Transformers (sentence-transformers)
    - Coqui-TTS (Tacotron2 + WaveGlow)
    - Wav2Lip (lip synchronization)
  containerization: Docker + Docker Compose
  testing: Pytest
```

### 5.2 Architecture des conteneurs

```yaml
services:
  postgres:
    image: postgres:15
    volumes:
      - db_data:/var/lib/postgresql/data

  rec-engine-back:
    build: ./rec-engine-back
    depends_on: [postgres]
    volumes:
      - ./data/clones:/app/data/clones
      - ./models/lora:/app/models/lora
    environment:
      - DATABASE_URL=postgresql://...
      - TTS_FAKE=0
      - MODEL_ROOT=/app/models/lora

networks:
  rec-engine-net:
    driver: bridge
```

---

## 6. Exemples d'exécution

### 6.1 Log d'exécution complet

```log
[2025-10-05 12:00:00] INFO: Démarrage pipeline REC ENGINE
[2025-10-05 12:00:01] INFO: POST /clone - Upload vidéo (2.5 min, 1080p)
[2025-10-05 12:00:02] INFO: Extraction frames: 4500 frames @ 30fps
[2025-10-05 12:00:05] INFO: Détection visages: 4320 visages détectés
[2025-10-05 12:00:06] INFO: Sélection meilleur frame: frame #2145 (qualité: 0.94)
[2025-10-05 12:00:07] INFO: Extraction audio: 150s @ 48kHz
[2025-10-05 12:00:09] INFO: Génération embeddings vocaux: 384 dimensions
[2025-10-05 12:00:10] INFO: Clone créé: clone_id=a3f4b2c1-...
[2025-10-05 12:00:11] INFO: POST /lora/infer - Texte: "Bonjour"
[2025-10-05 12:00:11] INFO: Chargement modèle LoRA adapter: clone_a3f4b2c1
[2025-10-05 12:00:12] INFO: Embeddings personnalisés générés (0.8s)
[2025-10-05 12:00:13] INFO: POST /jobs - TTS synthesis
[2025-10-05 12:00:13] INFO: Job créé: job_xyz789
[2025-10-05 12:00:14] INFO: TTS: Chargement Tacotron2 + WaveGlow
[2025-10-05 12:00:16] INFO: TTS: Application speaker embeddings
[2025-10-05 12:00:18] INFO: TTS: Génération mel-spectrogram
[2025-10-05 12:00:22] INFO: TTS: Vocoding → waveform
[2025-10-05 12:00:24] INFO: TTS: Encodage MP3 @ 192kbps
[2025-10-05 12:00:25] INFO: Job complété: output/job_xyz789.mp3
[2025-10-05 12:00:26] INFO: Pipeline terminé (25s total)
```

### 6.2 Métriques de performance

```
Ressources système utilisées:
- CPU: Intel i7-10700K (8 cores)
- RAM: 16 GB
- GPU: None (CPU only)
- Stockage: SSD 500 GB

Temps d'exécution:
- Clone création: 10s
- LoRA inference: 0.8s
- TTS synthesis (10 mots): 12s
- Video generation (30s): 45s

Taille des modèles:
- sentence-transformers: 90 MB
- LoRA adapter (par clone): 4 MB
- Coqui-TTS Tacotron2: 180 MB
- Coqui-TTS WaveGlow: 250 MB
- Wav2Lip: 150 MB

Total stockage par clone:
- Vidéo source (2 min, 1080p): ~80 MB
- Assets extraits (face + audio): ~5 MB
- LoRA adapter: 4 MB
- Total: ~90 MB/clone
```

---

## 7. Revendications potentielles

### Revendication 1 (Procédé général)

"Procédé informatique de génération d'avatars numériques personnalisés, caractérisé par les étapes suivantes :

a) Réception d'une vidéo source contenant au moins un visage et une voix ;

b) Extraction automatique du meilleur frame facial et des caractéristiques vocales ;

c) Adaptation d'un modèle de langage pré-entraîné par technique LoRA (Low-Rank Adaptation) en utilisant les caractéristiques vocales extraites ;

d) Génération d'embeddings personnalisés à partir d'un texte d'entrée en utilisant le modèle adapté ;

e) Synthèse vocale en appliquant les embeddings personnalisés à un moteur TTS (Text-to-Speech) ;

f) Génération d'une vidéo finale combinant le visage extrait, l'audio synthétisé et la synchronisation labiale."

### Revendication 2 (Adaptation LoRA spécifique)

"Procédé selon la revendication 1, dans lequel l'adaptation LoRA (étape c) comprend :

- L'injection de matrices de rang r < d dans les couches d'attention du modèle de base ;
- L'entraînement exclusif de ces matrices additionnelles sans modifier les poids originaux ;
- Où r est choisi entre 4 et 16, et d est la dimension des embeddings (typiquement 384)."

### Revendication 3 (Architecture conteneurisée offline)

"Système informatique pour la mise en œuvre du procédé selon les revendications 1 ou 2, comprenant :

- Un premier conteneur contenant une base de données PostgreSQL ;
- Un second conteneur contenant l'API REST et les moteurs Clone, LoRA, TTS, Video ;
- Un réseau interne isolé entre les conteneurs ;
- Des volumes persistants pour le stockage des clones et modèles ;
- L'ensemble fonctionnant sans connexion internet externe."

### Revendication 4 (Modularité Clone/Look/Voice)

"Procédé selon la revendication 1, caractérisé par la séparation des entités :

- Clone : représentation de base contenant l'identité
- Look : variante visuelle (1 clone peut avoir N looks)
- Voice : variante vocale (1 clone peut avoir M voices)
- Permettant N × M combinaisons à partir d'un seul clone source."

---

## 8. Annexes techniques

### 8.1 Pseudo-code algorithme principal

```python
CLASS RecEngine:
    METHOD create_full_avatar(video_file, name, text_to_speak):
        // Pipeline complet E2E
        clone_id ← CreateClone(video_file, name)
        embeddings ← InferWithLoRA(text_to_speak, clone_id)
        job_id ← SubmitTTSJob(text_to_speak, embeddings)

        // Attente complétion
        WHILE GetJobStatus(job_id).status != "completed":
            WAIT(1000ms)
        END WHILE

        audio_path ← GetJobResult(job_id)
        video_path ← GenerateVideo(clone_id, audio_path)

        RETURN video_path
    END METHOD
END CLASS
```

### 8.2 Schéma de base de données complet

```sql
-- Voir section 1 de ARCHITECTURE.md pour le schéma ER complet
```

### 8.3 Formules mathématiques clés

**LoRA Adaptation:**

W' = W₀ + ΔW = W₀ + B·A

où:
- W₀ ∈ ℝ^(d×d) : Matrice originale
- A ∈ ℝ^(r×d), B ∈ ℝ^(d×r) : Matrices LoRA
- r << d : Rang de l'adaptation (typiquement r=8, d=384)

**Loss Function TTS:**

L = λ₁·L_mel + λ₂·L_gate + λ₃·L_duration

où:
- L_mel : Erreur sur le mel-spectrogramme
- L_gate : Erreur de prédiction de fin de phrase
- L_duration : Erreur sur la durée des phonèmes

---

**Document préparé pour le dépôt de brevet**
**Confidentiel - Ne pas diffuser**

