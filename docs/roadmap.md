# Roadmap MVP REC ENGINE

Ce document présente la roadmap sur 14 semaines, organisée en 6 sprints, pour la réalisation du MVP de la plateforme REC ENGINE.

| Sprint | Période (semaines) | Objectifs clés                                                    | Threads impliqués                  |
| ------ | ------------------ | ----------------------------------------------------------------- | ---------------------------------- |
| **0**  | 1–2                | Initialisation technique : repos, Docker, design system, API mock | DevOps, UI/UX, Front-End, Back-End |
| **1**  | 3–4                | Création d’un avatar : upload vidéo, BDD, stub clonage vocal      | UI/UX, Back-End, DevOps, Front-End |
| **2**  | 5–6                | Gestion des looks & intégration TTS réel                          | UI/UX, Back-End, DevOps, Front-End |
| **3**  | 7–8                | Éditeur de script & preview audio                                 | UI/UX, Back-End, DevOps, Front-End |
| **4**  | 9–11               | Génération de la vidéo animée (pipeline, API `/generate-video`)   | UI/UX, Back-End, DevOps, Front-End |
| **5**  | 12–14              | Stabilisation finale, packaging offline, tests & documentation    | DevOps, Back-End, Front-End, UI/UX |

---

## Sprint 0 – Initialisation (Semaines 1–2)

**Objectifs :**

* Structurer les dépôts Git (`rec-engine-front`, `rec-engine-back`).
* Mettre en place l’orchestration Docker & CI (GitHub Actions).
* Livrer le design system (Figma + tokens Tailwind).
* Initialiser le layout Next.js + composants de base.
* Créer l’API FastAPI mockée (`/voices`, `/generate`, `/status`).

**Livrables :**

* README, Makefile, scripts de lancement.
* `docker-compose.yml` & variantes ARM.
* Figma & `tailwind.config.js`.
* Composants `Button`, `Input`, `Card`, `Sidebar`.
* Endpoints mockés et tests unitaires.

---

## Sprint 1 – Création d’un Avatar (Semaines 3–4)

**Objectifs :**

1. Page `/avatars/create` : formulaire, upload vidéo HD (≥2 min), nom & description.
2. Stockage en Base (PostgreSQL + SQLAlchemy + Alembic) : tables `clone`, `look`, `voice`, `script`, `video_project`.
3. Stub clonage vocal : création de `voice-clone.mp3` + extraction d’une image (`face.png`).
4. Endpoints :

   * `POST /avatar`
   * `GET /avatar/{id}`
   * `GET /avatar/{id}/preview/audio`
   * `GET /avatar/{id}/preview/look`

**Livrables :**

* Modèles SQLAlchemy & migrations Alembic.
* Services `avatar_service` & TTS stub.
* Composants UI/UX : `AvatarForm`, `VideoUpload`, `CloneStatus`, `LookPreview`, `AudioPreview`.
* Intégration front & tests (Pytest, Cypress ébauche).

---

## Sprint 2 – Gestion des Looks & TTS Réel (Semaines 5–6)

**Objectifs :**

1. Page `/avatars/{id}/looks` : afficher / ajouter / supprimer plusieurs looks.
2. Implémentation TTS réel : intégration d’un moteur open-source (ex. Coqui-TTS).
3. Endpoint :

   * `GET /looks`
   * `POST /looks`
   * Intégrer le moteur TTS dans `tts_service`.
4. Preview audio de chaque look.

**Livrables :**

* UI/UX : maquettes et specs pour la gestion des looks.
* Back-End : service TTS réel + endpoints CRUD looks.
* DevOps : container du moteur TTS, volumes.
* Front-End : `LookList`, `LookForm`, `AudioPlayer` connecté au vrai TTS.

---

## Sprint 3 – Éditeur de Script & Preview Audio (Semaines 7–8)

**Objectifs :**

1. Page `/script` : éditeur de texte riche, gestion du contenu et sauvegarde en BDD (`script`).
2. Endpoint :

   * `GET /scripts`
   * `POST /scripts`
   * `GET /script/{id}`
3. Preview audio via TTS réel (sélection de voix clonée, lecture intégrée).

**Livrables :**

* UI/UX : maquettes de l’éditeur, context menu, compteur de caractères.
* Back-End : endpoints CRUD scripts + association voix.
* Front-End : `ScriptEditor`, `ScriptList`, intégration audio.
* Tests : validation de la création et de la preview.

---

## Sprint 4 – Génération de Vidéo Animée (Semaines 9–11)

**Objectifs :**

1. Pipeline complet : synchronisation labiale, gestes & décor.
2. Endpoint : `POST /generate-video` + `/status-video/{job_id}` + `/video/{job_id}.mp4`.
3. Page `/create-video` : sélection clone, look, script, voix + lancement + preview vidéo.

**Livrables :**

* Service `video_service` intégrant SadTalker / outil facial.
* Endpoints de génération vidéo et monitoring.
* UI/UX : maquettes `CreateVideo`, loader vidéo.
* Front-End : `VideoForm`, `VideoPlayer`, polling status.
* DevOps : performance, ressources GPU CPU.

---

## Sprint 5 – Stabilisation & Packaging Offline (Semaines 12–14)

**Objectifs :**

1. Tests de robustesse & couverture API (>=90%).
2. Optimisations et refacto.
3. Packaging offline complet (bundles Docker, documentation).
4. Rédaction du manuel utilisateur & technique.

**Livrables :**

* Documentation `README.md`, `docs/*.md`, guide d’installation.
* Images Docker optimisées pour Mac, Linux, RPi.
* Suite de tests end-to-end finalisées.
* Présentation démo MVP.

---

## Évolutions prévues

**Fonctionnalités à venir :**

* **Multi-projects** : gestion de plusieurs projets vidéo par utilisateur.
* **Versioning des looks et scripts** : historique des modifications.
* **Import/Export SCORM** : intégration dans des LMS.
* **Interface CLI** : commandes en ligne pour automatisation.

**Améliorations techniques :**

* Passage en production de **Coqui-TTS** (optimisation GPU, modèles quantifiés).
* **Sécurisation des endpoints** : JWT, ACL, HTTPS.
* **Scalabilité** : migration vers Kubernetes pour orchestrer en cluster.
* **Monitoring & Alerts** : Prometheus + Grafana pour suivre la santé et la performance.
* **Tests end-to-end automatisés** : Cypress + GitHub Actions.
