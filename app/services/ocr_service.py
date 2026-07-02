import pytesseract
from PIL import Image
import io
import os
from typing import Dict, Any, List, Optional
from app.core.settings import settings


class OCRService:
    """Tesseract OCR 服务类"""

    def __init__(self):
        # Windows 用户需要指定 Tesseract 路径
        if os.name == 'nt' and settings.TESSERACT_PATH:
            pytesseract.pytesseract.tesseract_cmd = settings.TESSERACT_PATH

    async def recognize(
            self,
            image_bytes: bytes,
            lang: str = None,
            psm: int = None
    ) -> Dict[str, Any]:
        """
        执行 OCR 识别

        Args:
            image_bytes: 图片的二进制数据
            lang: 识别语言，默认使用 settings 中的配置
            psm: 页面分割模式，默认使用 settings 中的配置

        Returns:
            包含识别结果和详细信息的字典
        """

        # 使用配置中的默认值
        lang = lang or settings.OCR_DEFAULT_LANG
        psm = psm or settings.OCR_DEFAULT_PSM
        try:
            # 读取图片
            image = Image.open(io.BytesIO(image_bytes))

            # 配置参数
            custom_config = f"--oem 3 --psm {psm}"

            # 执行识别
            text = pytesseract.image_to_string(image, lang=lang, config=custom_config)

            # 获取详细数据（含位置和置信度）
            data = pytesseract.image_to_data(image, lang=lang, output_type=pytesseract.Output.DICT)

            # 构建详细结果
            words = []
            for i in range(len(data['text'])):
                word = data['text'][i].strip()
                if word:
                    words.append({
                        "text": word,
                        "confidence": data['conf'][i] if data['conf'][i] != -1 else None,
                        "bbox": {
                            "left": data['left'][i],
                            "top": data['top'][i],
                            "width": data['width'][i],
                            "height": data['height'][i]
                        }
                    })

            return {
                "status": "success",
                "full_text": text.strip(),
                "word_count": len(words),
                "words": words,
                "image_size": {
                    "width": image.width,
                    "height": image.height
                }
            }
        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }