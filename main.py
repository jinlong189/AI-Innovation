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