from openai import OpenAI
import os
import json

# 信息文本匹配 关联匹配

client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)


# few-shot 示例
examples_data = {
    "是": [
        ("公司ABC发布了季度财报,显示盈利增长。", "财报披露,公司ABC利润上升"),
        ("公司ITCAST发布了季度财报,显示盈利增长。", "财报披露,公司ITCAST利润上升"),
    ],
    "不是": [
        ("黄金价格下跌,投资者抛售。", "外汇市场交易额创下新高"),
        ("央行宣布降息,刺激经济增长。", "新能源技术的创新。"),
    ],
}

questions = [
    ("股票市场今日大涨,投资者乐观。", "持续上涨的市场让投资者感到满意。"),
    ("油价大幅下跌,能源公司面临挑战。", "未来智能城市的建设趋势愈发明显。"),
    ("利率上升,影响房地产市场。", "高利率对房地产有一定冲击。"),
    ("科技股表现强劲,推动市场上涨。", "科技行业的增长带动了整体市场的上涨。"),
    ("全球经济放缓,贸易紧张局势加剧。", "全球经济增长放缓,贸易关系紧张。"),
]

"""
system , content : 角色说明



for question in questions:
    user , content : question
"""

messages = [
    {"role": "system", "content": f"你帮我完成文本匹配，我给你2个句子，被[]包围，你判断他们是否匹配，回答'是'或'不是',参考下面的示例："},
]

for key,value in examples_data.items():
    for example in value:
        messages.append({"role": "user", "content": f"文本1:{example[0]},文本2:{example[1]}"})
        messages.append({"role": "assistant", "content": key})



for question in questions:

    response = client.chat.completions.create(
        model="qwen3-max",  # 您可以按需更换为其它
        messages=messages + [{"role": "user", "content": f"文本1:{question[0]},文本2:{question[1]}"}],
    )

    print(response.choices[0].message.content)
