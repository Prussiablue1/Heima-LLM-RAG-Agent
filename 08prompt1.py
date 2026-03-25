from openai import OpenAI
import os
import json

# 信息抽取示例，基于文本内容抽取结构化信息
# 向模型解释什么是 信息抽取任务
# 让模型按照指定的Json格式输出结果
os.environ["NO_PROXY"] = "localhost,127.0.0.1" # 设置不使用代理访问本地 Ollama 服务

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # 随便填（必须有，但不会校验）
)



schema = ["日期", "股票名称", "开盘价", "收盘价", "成交量"]

# few-shot 示例
examples_data = [
    {
        "content": "2023-01-10,股市震荡。股票强大科技A股今日开盘价100人民币,一度飙升至105人民币,随后回落至98人民币,最终以102人民币收盘,成交量达到520000。",
        "answers": {
            "日期": "2023-01-10",
            "股票名称": "强大科技A股",
            "开盘价": "100人民币",
            "收盘价": "102人民币",
            "成交量": "520000",
        },
    },
    {
        "content": "2024-05-16,股市波动。股票英伟达美股今日开盘价105美元,一度飙升至109美元,随后回落至100美元,最终以116美元收盘,成交量达到3560000。",
        "answers": {
            "日期": "2024-05-16",
            "股票名称": "英伟达美股",
            "开盘价": "105美元",
            "收盘价": "116美元",
            "成交量": "3560000",
        },
    },
]

questions = [
    "2025-06-06,股市波动。股票黑马程序员A股今日开盘价200人民币,一度飙升至211人民币,随后回落至201人民币,最终以206人民币收盘。",
    "2024-06-10,股市震荡。股票强大科技A股今日开盘价110人民币,一度飙升至115人民币,随后回落至108人民币,最终以112人民币收盘,成交量达到620000。",
    "2024-06-11,股市震荡。股票英伟达美股今日开盘价120美元,一度飙升至125美元,随后回落至118美元,最终以122美元收盘,成交量达到4000000。",
    "2025-06-16,股市震荡。股票传智教育A股今日开盘价66人民币,一度飙升至70人民币,随后回落至65人民币,最终以68人民币收盘,成交量达到123000。",
]

"""
system , content : 角色说明

user , content : 用户样例1
assistant , content : 模型样例1
user , content : 用户样例2
assistant , content : 模型样例2

for question in questions:
    user , content : question
"""

messages = [
    {"role": "system", "content": f"你帮我完成信息抽取,我给你句子,你抽取{schema}信息,按JSON字符串输出,如果某些信息不存在,用'原文未提及'来表示,参考下面的示例。"},
]

for example in examples_data:
    messages.append({"role": "user", "content": example["content"]})
    messages.append({"role": "assistant", "content": json.dumps(example["answers"], ensure_ascii=False)})


for question in questions:
    
    response = client.chat.completions.create(
        model="qwen3:4b",  # 您可以按需更换为其它
        messages=messages + [{"role": "user", "content": f"按照示例的格式，抽取以下文本的信息：{question}"}],
    )

    print(response.choices[0].message.content)