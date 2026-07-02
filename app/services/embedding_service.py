import os
# 关键：强制离线，禁止任何网络请求，彻底解决超时问题
os.environ['HF_HUB_OFFLINE'] = '1'
# 也可以顺带指定一下缓存目录（与 settings 保持一致）
os.environ['HUGGINGFACE_HUB_CACHE'] = "D:/model_file/embedding"  #和settings一样，因为配置了环境变狼，所以这块可以不写了
from app.core.settings import settings
from sentence_transformers import SentenceTransformer

# 全局单例模型（只加载一次，性能极高）
model = SentenceTransformer(settings.MODEL_NAME)

class EmbeddingService:
    @staticmethod
    def encode(sentences: list[str]) -> list[list[float]]:
        embeddings = model.encode(sentences)
        return embeddings.tolist()