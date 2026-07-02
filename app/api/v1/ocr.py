from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.ocr_service import OCRService

router = APIRouter()
ocr_service = OCRService()


@router.post("/ocr")
async def ocr_recognize(
        file: UploadFile = File(..., description="图片文件"),
        lang: str = "chi_sim+eng",
        psm: int = 6
):
    """
    OCR 文字识别接口
    """
    # 校验文件类型
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="文件必须是图片类型")

    # 读取文件内容
    image_bytes = await file.read()

    # 调用 OCR 服务
    result = await ocr_service.recognize(image_bytes, lang, psm)

    if result["status"] == "error":
        raise HTTPException(status_code=500, detail=result["message"])

    return result


@router.get("/health")
async def health_check():
    return {"status": "healthy", "message": "OCR service is running"}