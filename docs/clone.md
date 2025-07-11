# Feature Clone

## Contexte  
Un Clone = un Avatar simplifié.

## Endpoints  

### POST /clone  
- **Form-data**  
  - `name` (string, obligatoire)  
  - `description` (string, optionnel)  
  - `file` (video/mp4)  
- **Réponse**  
  ```json
  { "clone_id": "uuid-v4" }
