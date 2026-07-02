# import fitz          # PyMuPDF
# import pytesseract
# from PIL import Image
# import io
#
# file_path = r"C:\Users\jinlo\Desktop\test\testOcr.tif"
# doc = fitz.open(file_path)
# text = ""
# for page_num in range(len(doc)):
#     page = doc[page_num]
#     # 将页面渲染为图像（分辨率可调）
#     pix = page.get_pixmap(dpi=200)
#     img = Image.open(io.BytesIO(pix.tobytes("png")))
#     # 使用 Tesseract OCR
#     text += pytesseract.image_to_string(img, lang="eng") + "\n"
# print(text)


import fitz  # PyMuPDF（注意是 fitz，不是 fritz）
import easyocr
from PIL import Image
import io
import numpy as np  # 用于转换图像为数组

# 初始化 EasyOCR（支持英文和中文）
reader = easyocr.Reader(['en', 'ch_sim'])  # 首次运行会自动下载模型

file_path = r"C:\Users\jinlo\Desktop\test\testOcr.tif"
doc = fitz.open(file_path)
full_text = ""

for page_num in range(len(doc)):
    page = doc[page_num]
    pix = page.get_pixmap(dpi=200)
    # 注意：BytesIO 大小写正确
    img = Image.open(io.BytesIO(pix.tobytes("png")))

    # 关键修改：将 PIL Image 转换为 NumPy 数组
    img_np = np.array(img)

    # EasyOCR 直接识别 NumPy 数组
    result = reader.readtext(img_np)
    page_text = "\n".join([item[1] for item in result])  # item[1] 是识别出的文字
    full_text += page_text + "\n"

print(full_text)


# def check_tiff_manual(file_path):
#     with open(file_path, 'rb') as f:
#         header = f.read(4)  # 读取前四个字节
#
#     if header in (b'II*\x00', b'MM\x00*'):
#         print("这是一个真正的标准 TIFF 文件。")
#     elif header in (b'II+\x00', b'MM\x00+'):
#         print("这是一个 BigTIFF 文件。")
#     else:
#         print(f"这不是一个 TIFF 文件。文件头为: {header.hex()}")
#
#
# # 使用示例
# file_path = r"C:\Users\jinlo\Desktop\test\testOcr.tif"
# check_tiff_manual(file_path)
