## [0.2.0] – 2025-06-19
### Added
- Looks : CRUD complet + preview audio (routes `/avatars/{id}/looks/*`)
- Jobs : endpoints `/generate`, `/status/{id}`, `/jobs/{id}`
- Stub TTS & variable d’env `TTS_FAKE`
- CI GitHub : Postgres service, migrations auto, Ruff, tests
- Dockerfile CPU-only (requirements pin)

### Fixed
- Nettoyage des looks stub dans `list_looks`
- Compatibilité NumPy/Numba sur CPU

### Removed
- —
