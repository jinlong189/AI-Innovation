# import os
# # 配置 Hugging Face 镜像
# os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'
# os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
# os.environ['HUGGINGFACE_HUB_CACHE'] = 'D:\model_file\embedding'
# from sentence_transformers import SentenceTransformer, util
#
# # 1. 加载预训练模型（常用轻量模型：all-MiniLM-L6-v2）
# model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
#
# # 2. 准备句子列表
# sentences = [
#     "我喜欢机器学习",
#     "Python是很好的编程语言",
#     "深度学习很有趣"
# ]
#
# # 3. 生成句子嵌入（向量）
# embeddings = model.encode(sentences, convert_to_tensor=True)
# print("embeddings：\n", embeddings)
# # 4. 计算句子间的余弦相似度
# similarity_matrix = util.cos_sim(embeddings, embeddings)
# print("句子相似度矩阵：\n", similarity_matrix)






import os

from sqlalchemy.dialects.mssql import JSON

# ----- 可选：配置镜像和缓存目录（加速下载，避免C盘爆满）-----
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'          # 国内镜像
os.environ['HUGGINGFACE_HUB_CACHE'] = 'D:/model_file/embedding'       # 自定义缓存路径
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
# -----------------------------------------------------------
from langchain_huggingface import HuggingFaceEmbeddings


# 1. 初始化嵌入模型（指定一个 SentenceTransformer 支持的模型名）
model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"  # 你也可以换成 paraphrase-multilingual-MiniLM-L12-v2
embeddings = HuggingFaceEmbeddings(model_name=model_name)

# 2. 准备文本列表
texts = [
    "我喜欢用Python进行数据分析和机器学习",
    "文本向量化是自然语言处理的基础步骤",
    "深度学习模型可以生成高质量的文本表示"
]

# 3. 批量生成文档向量（返回 list of list）
doc_embeddings = embeddings.embed_documents(texts)
print(f"文档向量维度: {len(doc_embeddings[0])}")
print("第一个文档向量的前5个元素:", doc_embeddings[0][:5])

# 4. 生成单个查询向量
query = "机器学习的应用"
query_embedding = embeddings.embed_query(query)
print(f"查询向量维度: {len(query_embedding)}")
print("查询向量前5个元素:", query_embedding[:5])

# 5. 可选：计算相似度（使用余弦相似度）
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# 将查询向量与所有文档向量计算相似度
sims = cosine_similarity([query_embedding], doc_embeddings)[0]
for i, sim in enumerate(sims):
    print(f"与文档{i+1}的相似度: {sim:.4f}")