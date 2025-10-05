from sentence_transformers import SentenceTransformer

_MODEL = None

def load_embedding_model():
    global _MODEL
    if _MODEL is None:
        # Charge le modèle HF pour les embeddings
        _MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return _MODEL

def infer_lora(text: str, clone_id: str, version: str = "v0.1") -> list[float]:
    model = load_embedding_model()
    # renvoie un vecteur 384-dimensions
    vec = model.encode(text, convert_to_numpy=True).tolist()
    return vec
