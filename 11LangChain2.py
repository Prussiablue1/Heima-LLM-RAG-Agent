
from langchain_community.llms.tongyi import Tongyi

model = Tongyi(model="qwen-max")

res = model.invoke(input="你是谁呀能做什么?")
print(res)

res = model.stream(input="你是谁呀能做什么?")
for r in res:
    print(r, end="", flush=True) # flush=True 确保每次输出都立即显示，而不是等待缓冲区满了才显示










