import tempfile
import os
from fastapi import APIRouter,File, UploadFile
from app.utils.file_loader import FileLoader
from app.utils.text_splitter import TextSplitter
from app.models.schema import TextRequest, VectorResponse
from app.services.embedding_service import EmbeddingService

router = APIRouter()

@router.post("/vectorize", response_model=VectorResponse)
def vectorize(request: TextRequest):
    vectors = EmbeddingService.encode(request.sentences)
    return {"vectors": vectors}


@router.post("/process")
async def process_file(file: UploadFile = File(...)):
    # 创建临时文件
    suffix = os.path.splitext(file.filename)[1]  # 保留扩展名，如 .pdf, .txt, .png
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        content = await file.read()
        tmp.write(content)
        temp_path = tmp.name

    try:
        # 加载文本
        full_text = FileLoader.load(temp_path)
        # 分块
        chunks = TextSplitter.split(full_text)
        # 向量化
        vectors = EmbeddingService.encode(chunks)
        # 构造返回
        return {"vectors": vectors}
    finally:
        # 清理临时文件
        if os.path.exists(temp_path):
            os.remove(temp_path)