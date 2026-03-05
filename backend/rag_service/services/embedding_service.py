from sentence_transformers import SentenceTransformer
from config import Config

class EmbeddingService:
    def __init__(self):
        self.model = SentenceTransformer(Config.EMBEDDING_MODEL_NAME)

    def generate_embedding(self, text: str):
        # model.encode returns a numpy array, convert to list for SQL
        embedding = self.model.encode(text)
        return embedding.tolist()

# Load model once at startup
embedding_service = EmbeddingService()
