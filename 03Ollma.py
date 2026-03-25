from openai import OpenAI
import os

os.environ["NO_PROXY"] = "localhost,127.0.0.1" # 设置不使用代理访问本地 Ollama 服务

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # 随便填（必须有，但不会校验）
)

completion = client.chat.completions.create(
    model="qwen3:4b",  # 您可以按需更换为其它深度思考模型
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "你是谁？能做些什么？"},
    ],
    stream=True,
)

for chunk in completion:
    print(chunk.choices[0].delta.content, end="", flush=True)
