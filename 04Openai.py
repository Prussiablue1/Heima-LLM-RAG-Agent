from openai import OpenAI
import os


client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)


response = client.chat.completions.create(
    model="qwen3-max",  # 您可以按需更换为其它深度思考模型
    messages=[
        {"role": "system", "content": "你是一个AI助手，并且回答很简洁."},
        {"role": "user", "content": "小明有两条宠物狗。"},
        {"role": "assistant", "content": "好的。"},
        {"role": "user", "content": "小红有3条宠物猫。"},
        {"role": "assistant", "content": "好的。"},
        {"role": "user", "content": "总共有几个宠物呢？"},
    ],
    stream=True,
)


for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)  # 不换行
