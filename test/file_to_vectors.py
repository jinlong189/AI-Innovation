import os
import glob
import numpy as np
from PIL import Image
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

# ---- 强制离线（双保险） ----
os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'


# ---- 读取文件（同上，未变） ----
def read_file_to_text(file_path: str) -> str:
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.txt':
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    elif ext == '.pdf':
        import fitz
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text
    elif ext in ['.png', '.jpg', '.jpeg', '.tif', '.tiff']:
        import easyocr
        reader = easyocr.Reader(['en', 'ch_sim'])
        img = Image.open(file_path).convert('RGB')
        img_np = np.array(img)
        result = reader.readtext(img_np, detail=0)
        return "\n".join(result)
    else:
        raise ValueError(f"不支持的文件格式: {ext}")


# ---- 分块 ----
def split_text_into_chunks(text: str, chunk_size: int = 1200, chunk_overlap: int = 200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=[
            "\n\n## ",  # 优先按二级标题（如 "## How Credit Cards Work"）切
            "\n\n",  # 其次按段落（双换行）
            "\n",  # 再次按单换行
            "。", "！", "？", "；",  # 中文句号级
            "，", "、",  # 中文逗号级
            " ",  # 空格
            ""  # 最终 fallback
        ]
    )
    return splitter.split_text(text)


# ---- 向量化（使用本地快照） ----
def embed_chunks(chunks: list[str], cache_root: str = "D:/model_file/embedding") -> np.ndarray:
    model_id = "sentence-transformers/all-MiniLM-L6-v2"
    # 构造缓存中的 models--... 文件夹名
    folder_name = f"models--{model_id.replace('/', '--')}"
    snapshots_dir = os.path.join(cache_root, folder_name, "snapshots")
    # 查找所有快照
    snapshot_paths = glob.glob(os.path.join(snapshots_dir, "*"))
    if not snapshot_paths:
        raise FileNotFoundError(f"未找到模型缓存，请检查 {snapshots_dir} 是否存在有效快照。")
    # 取最新的快照
    latest_snapshot = max(snapshot_paths, key=os.path.getmtime)
    print(f"加载本地模型: {latest_snapshot}")
    model = SentenceTransformer(latest_snapshot)  # 直接用路径加载
    embeddings = model.encode(chunks, convert_to_numpy=True)
    return embeddings


# ---- 主流程 ----
def main(file_path: str):
    print(f"📄 读取文件: {file_path}")
    full_text = read_file_to_text(file_path)
    print(f"✅ 读取成功，字符数: {len(full_text)}")

    print("✂️ 分块...")
    chunks = split_text_into_chunks(full_text)
    print(f"✅ 生成 {len(chunks)} 个块")
    for i, chunk in enumerate(chunks[:3]):
        print(f"  块{i + 1}: {chunk[:50]}...")

    print("🧠 向量化...")
    vectors = embed_chunks(chunks)
    print(f"✅ 向量形状: {vectors.shape}")
    return chunks, vectors


if __name__ == "__main__":
    test_file = r"C:\Users\jinlo\Desktop\test\Credit Card Guide.pdf"
    chunks, vectors = main(test_file)