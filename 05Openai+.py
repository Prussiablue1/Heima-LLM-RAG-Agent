from openai import OpenAI

client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

messages = [
    {"role": "system", "content": "你是一个AI助手，并且回答很简洁."}
]

while True:
    user_input = input("你: ")

    # 加入用户输入
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="qwen3-max",
        messages=messages,
        stream=True,
    )

    reply = ""

    for chunk in response:
        if chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            print(content, end="", flush=True)
            reply += content

    print()

    # 把模型回复也存进去
    messages.append({"role": "assistant", "content": reply})