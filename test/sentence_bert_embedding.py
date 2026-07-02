# from sentence_transformers import SentenceTransformer
#
# # 直接使用模型名称（名称必须与文件夹后缀完全一致）
# model = SentenceTransformer("D:/model_file/embedding/models--sentence-transformers--all-MiniLM-L6-v2/snapshots/c9745ed1d9f207416be6d2e6f8de32d1f16199bf")
#
# # 测试编码
# embeddings = model.encode("你好世界")
# print("✅ 加载成功！向量维度：", embeddings.shape)



import os
# 必须放在所有 import 之前
os.environ['HF_HUB_OFFLINE'] = '1'
# os.environ['HUGGINGFACE_HUB_CACHE'] = 'D:/model_file/embedding'   # 缓存根目录

from sentence_transformers import SentenceTransformer

# 直接告诉库你的缓存总目录，它会自动在 snapshots 里找最新版本
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    # cache_folder="D:/model_file/embedding"  # 指向包含 models--... 的上级目录
)

embeddings = model.encode("你好世界")
print("✅ 加载成功！")




# import os
# from sentence_transformers import SentenceTransformer
#
# base_path = "D:/model_file/embedding/models--sentence-transformers--all-MiniLM-L6-v2"
# snapshots_dir = os.path.join(base_path, "snapshots")
# # 获取 snapshots 下的第一个哈希文件夹
# version_dir = os.path.join(snapshots_dir, os.listdir(snapshots_dir)[0])
#
# model = SentenceTransformer(version_dir)
# embeddings = model.encode("你好世界")
# print("✅ 加载成功！")
