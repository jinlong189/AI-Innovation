from app.core.settings import settings
from sentence_transformers import SentenceTransformer

# 全局单例模型（只加载一次，性能极高）
model = SentenceTransformer(settings.MODEL_NAME)

class EmbeddingService:
    @staticmethod
    def encode(sentences: list[str]) -> list[list[float]]:
        embeddings = model.encode(sentences)
        return embeddings.tolist()