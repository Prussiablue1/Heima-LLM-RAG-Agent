from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

# zero-shot prompt template

prompt_template = PromptTemplate.from_template(
    "我的邻居性{lastname}，刚生了{gender}，你帮我起个名字，简短回答。"
)


"""
# .format()方法可以用来填充模板中的占位符
prompt_text = prompt_template.format(lastname="张", gender="女儿")

model = Tongyi(model="qwen-max")

response = model.stream(prompt_text)

for chunk in response:
    print(chunk, end="", flush=True)
"""

model = Tongyi(model="qwen-max")

chain = prompt_template | model

res = chain.invoke(input={"lastname": "张", "gender": "女儿"})
print(res)
