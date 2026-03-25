from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.runnables.base import RunnableSerializable

# 类似 pipeline 的链式调用，链式调用的输入输出都是 dict 格式，且会自动传递参数

chatpt = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个边塞诗人，可以写诗"),
        MessagesPlaceholder(variable_name="history"),
        ("human", "请你写一首唐诗，别说废话！"),
    ]
)

history_data = [
    ("human", "请你写一首边塞诗"),
    (
        "assistant",
        "好的，以下是一首边塞诗：\n\n《出塞》\n\n秦时明月汉时关，万里长征人未还。\n但使龙城飞将在，不教胡马度阴山。",
    ),
    ("human", "好诗！请你再写一首边塞诗"),
    (
        "assistant",
        "这是另一首边塞诗：\n\n《塞下曲》\n\n月黑雁飞高，单于夜遁逃。\n欲将轻骑逐，大雪满弓刀。",
    ),
]


model = ChatTongyi(model="qwen-max")

Chain: RunnableSerializable = chatpt | model
print(type(Chain))


res = Chain.invoke(input={"history": history_data})
print(res.content, type(res))

for chunk in Chain.stream(input={"history": history_data}):
    print(chunk.content, end="", flush=True)
