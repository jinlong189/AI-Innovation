import os

# 强制离线
# os.environ["HF_HUB_OFFLINE"] = "1"
# os.environ["TRANSFORMERS_OFFLINE"] = "1"
# 指定HF缓存根目录
# os.environ["HUGGINGFACE_HUB_CACHE"] = r"D:\model_file\embedding"
# 禁用旧的sentence-transformers本地路径逻辑（避免干扰）
# os.environ.pop("SENTENCE_TRANSFORMERS_HOME", None)
from fastapi import FastAPI
from app.api.v1.vectorize import router as vectorize_router
from app.api.v1.ocr import router as ocr_router
from app.core.settings import settings

app = FastAPI(
    title="OCR & Sentence API",  # 可以改为 "OCR & Sentence API"
    description="提供 OCR 文字识别和向量化服务"
)

# 挂载路由
app.include_router(vectorize_router, prefix=settings.API_PREFIX)
app.include_router(ocr_router, prefix=settings.API_PREFIX)
# app.include_router(process, prefix=settings.API_PREFIX)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",  # ✅ 只改这一行！
        host=settings.HOST,
        port=settings.PORT,
        reload=True
    )