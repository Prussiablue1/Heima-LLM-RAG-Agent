from langchain_community.chat_models.tongyi import ChatTongyi

chat = ChatTongyi(model="qwen3-max")

messages = [
    # (角色，内容) 角色可以是 system、human、ai
    ("system", "你是一个来自边塞的诗人，擅长写唐诗。"),
    ("human", "给我写一首唐诗"),
    ("ai", "锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。"),
    ("human", "按照你上一个回复的风格，再写一首唐诗。"),
]

res = chat.stream(messages)

for chunk in res:
    print(chunk.content, end="", flush=True)