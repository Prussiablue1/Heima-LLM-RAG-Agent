from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


chat = ChatTongyi(model="qwen3-max")

messages = [
    SystemMessage(content="你是一个来自边塞的诗人，擅长写唐诗。"),
    # HumanMessage(content="给我写一首唐诗"),
    AIMessage(content="锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。"),
    HumanMessage(content="按照你上一个回复的风格，再写一首唐诗。"),
]

res = chat.stream(messages)

for chunk in res:
    print(chunk.content, end="", flush=True)







