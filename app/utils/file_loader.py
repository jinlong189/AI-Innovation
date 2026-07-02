import os
from PIL import Image
import numpy as np
import fitz  # PyMuPDF
import easyocr
import io

class FileLoader:
    """文件加载工具类（无状态，纯函数）"""
    _ocr_reader = None  # 类级别缓存，避免重复初始化模型

    @classmethod
    def _get_ocr_reader(cls):
        """全局复用OCR实例，只初始化一次"""
        if cls._ocr_reader is None:
            cls._ocr_reader = easyocr.Reader(['en', 'ch_sim'])
        return cls._ocr_reader

    @staticmethod
    def load_txt(file_path: str) -> str:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    @classmethod
    def load_pdf(cls, file_path: str) -> str:
        full_text = ""
        ocr_reader = cls._get_ocr_reader()
        # 核心修复：with 上下文管理器，无论正常/异常都会自动关闭文档，释放Windows文件锁
        with fitz.open(file_path) as doc:
            for page in doc:
                page_raw_text = page.get_text().strip()
                # 优化逻辑：单页文字极少就走OCR，兼容图文混合PDF
                if len(page_raw_text) < 3:
                    # 当前页面是图片页，执行OCR
                    pix = page.get_pixmap(dpi=200)
                    img = Image.open(io.BytesIO(pix.tobytes("png")))
                    img_np = np.array(img)
                    ocr_res = ocr_reader.readtext(img_np)
                    page_raw_text = "\n".join([item[1] for item in ocr_res])
                full_text += page_raw_text + "\n"
        # with 代码块结束，doc 自动关闭，文件锁立刻释放
        return full_text

    @classmethod
    def load_pdf_for_image(cls, file_path: str) -> str:
        """纯扫描PDF兜底OCR，复用缓存OCR，with释放文件"""
        reader = cls._get_ocr_reader()
        full_text = ""
        with fitz.open(file_path) as doc:
            for page_num in range(len(doc)):
                page = doc[page_num]
                pix = page.get_pixmap(dpi=200)
                img = Image.open(io.BytesIO(pix.tobytes("png")))
                img_np = np.array(img)
                result = reader.readtext(img_np)
                page_text = "\n".join([item[1] for item in result])
                full_text += page_text + "\n"
        return full_text

    @classmethod
    def load_image(cls, file_path: str) -> str:
        reader = cls._get_ocr_reader()
        img = Image.open(file_path).convert('RGB')
        img_np = np.array(img)
        result = reader.readtext(img_np, detail=0)
        return "\n".join(result)


    @classmethod
    def load(cls, file_path: str) -> str:
        """统一入口，根据扩展名自动选择加载方式"""
        ext = os.path.splitext(file_path)[1].lower()
        if ext == '.txt':
            return cls.load_txt(file_path)
        elif ext == '.pdf':
            # 修复：不再重复传入 cls，参数匹配
            return cls.load_pdf(file_path)
        elif ext in ['.png', '.jpg', '.jpeg', '.tif', '.tiff']:
            return cls.load_image(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {ext}")