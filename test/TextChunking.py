from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. 准备你的文本（使用三引号多行字符串）
full_text = """
这是第一段文本。包含一些内容。
这是第二段，它和第一段相关。
第三段的话题可能发生变化。
第四段继续前面的讨论。
第五段结束整个内容。
"""

# 2. 创建分割器，设置滑动窗口效果
splitter = RecursiveCharacterTextSplitter(
    chunk_size=30,              # 每个块的目标大小（按字符数）
    chunk_overlap=20,            # 重叠长度（滑动窗口核心参数）
    length_function=len,         # 计算长度的方法
    separators=["\n\n", "\n", "。", "！", "？", "，", "、", " ", ""]  # 针对中文优化
)

# 3. 执行切分
chunks = splitter.split_text(full_text)

# 4. 输出结果
for i, chunk in enumerate(chunks):
    print(f"块 {i+1}（长度 {len(chunk)}）:")
    print(chunk)
    print("-" * 50)























# from langchain_text_splitters import RecursiveCharacterTextSplitter
#
# text = "A.This is the first sentence.B.This is the second sentence.C.This is the third sentence.D.This is the fourth sentence."
#
# splitter = RecursiveCharacterTextSplitter(
#     chunk_size=30,
#     chunk_overlap=10,
#     length_function=len,
#     separators=["\n\n", "\n", ".", ",", " ", ""]  # 注意顺序
# )
#
# chunks = splitter.split_text(text)
# for i, chunk in enumerate(chunks):
#     print(f"块{i+1}: {chunk}")



# from langchain_text_splitters import RecursiveCharacterTextSplitter
#
# # 注意：在点号后面添加了空格
# text = "A. This is the first sentence. B. This is the second sentence. C. This is the third sentence. D. This is the fourth sentence."
#
# splitter = RecursiveCharacterTextSplitter(
#     chunk_size=100,
#     chunk_overlap=20,
#     length_function=len,
#     separators=["\n\n", "\n", ". ", ", ", " ", ""]   # 点号+空格是关键
# )
#
# chunks = splitter.split_text(text)
# for i, chunk in enumerate(chunks):
#     print(f"块{i+1}: {chunk}")