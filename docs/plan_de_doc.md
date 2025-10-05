doc/README.md – Vue d’ensemble

Contexte & objectifs : brève présentation du projet et de sa valeur ajoutée

Architecture générale : schéma high-level (services, flux de données, bases)

Stack technique : liste des technos (FastAPI, SQLAlchemy, Alembic, Coqui-TTS, etc.)

doc/INSTALL.md – Mise en route

Prérequis (Python, Postgres, env vars…)

Installation pas à pas

Lancement en local (docker-compose ou scripts)

Exécution des migrations Alembic

doc/API.md – Endpoints détaillés
Pour chaque ressource (avatars, looks, clones, jobs, voices)

Route, méthode HTTP, payload et réponse (avec exemples)

Description de chaque champ

Codes d’erreur possibles

doc/ARCHITECTURE.md – Détails techniques

Diagramme de classes / entités SQL

Organigramme des modules Python (routers, services, schemas)

Flux de traitement pour la création d’un clone/look/avatar

Gestion des stubs vs prod (TTS_FAKE, Coqui-TTS)

doc/CONTRIBUTING.md – Comment contribuer

Style de code et linting (Ruff, Black)

Comment lancer les tests

Process Git (branches, PR, CI)

doc/ROADMAP.md – Évolutions prévues

Fonctionnalités à venir

Améliorations techniques (ex. passage en prod Coqui-TTS, sécurisation des endpoints)