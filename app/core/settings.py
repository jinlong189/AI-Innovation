# import os
# 🔥 强制彻底离线（100%阻断所有网络请求）
# os.environ["HF_HUB_OFFLINE"] = "1"
# os.environ["TRANSFORMERS_OFFLINE"] = "1"
# os.environ["SENTENCE_TRANSFORMERS_OFFLINE"] = "1"
#
# # 禁用警告
# os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    API_PREFIX: str = "/api/v1"
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    # 👇 这里填【你自己的真实模型路径】（复制你电脑里的）
    # MODEL_NAME: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    # MODEL_NAME: str = "sentence-transformers/all-MiniLM-L6-v2"
    # MODEL_NAME: str = "D:/model_file/embedding/models--sentence-transformers--all-MiniLM-L6-v2/snapshots/c9745ed1d9f207416be6d2e6f8de32d1f16199bf"
    MODEL_NAME: str = "D:/model_file/embedding/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
    # MODEL_CACHE_DIR: str = "D:/model_file/embedding"  # 因为配置了环境变狼，所以这块可以不写了

    # ========== 新增 OCR 配置 ==========
    # Tesseract 路径（Windows 需要指定）
    TESSERACT_PATH: str = r"D:\Program Files\Tesseract-OCR\tesseract.exe"
    # 默认语言
    OCR_DEFAULT_LANG: str = "chi_sim+eng"
    # 默认页面分割模式
    OCR_DEFAULT_PSM: int = 6
    # 默认引擎模式
    OCR_DEFAULT_OEM: int = 3

settings = Settings()