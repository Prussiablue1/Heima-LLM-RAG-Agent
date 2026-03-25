from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi

# chatpt的提示词设计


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


prompt_text = chatpt.invoke(input={"history": history_data}).to_string()


model = ChatTongyi(model="qwen-max")


res = model.invoke(prompt_text)
print(res.content,type(res))




