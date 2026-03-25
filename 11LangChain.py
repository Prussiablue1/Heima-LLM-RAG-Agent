from langchain_community.llms.tongyi import Tongyi

# 这里用 qwen 而不是 qwen3 是因为 qwen3 是聊天模型，而qwen 是基础模型，适合直接调用生成文本
llm = Tongyi(model="qwen-max")

# invoke 方法直接调用模型，参数为输入的字符串
res = llm.invoke(input="你是谁呀能做什么?")
print(res)


"""
from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="qwen3:4b")
res = llm.invoke("帮我讲个笑话")
print(res)
"""


