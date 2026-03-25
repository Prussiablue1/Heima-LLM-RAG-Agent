
from openai import OpenAI
import os


os.environ["NO_PROXY"] = "localhost,127.0.0.1" # 设置不使用代理访问本地 Ollama 服务

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # 随便填（必须有，但不会校验）
)


example_data = {
    '新闻报道': '今日，央行发布公告宣布降低利率，以刺激经济增长。这一降息举措将影响贷款利率，并在未来几个季度内对金融市场产生影响。',
    '财务报道': '公司年度财务报告显示，去年实现了稳步增长的盈利，同时资产负债表呈现强劲的状况。',
    '公司公告': 'ABC公司今日发布公告称，已成功完成对XYZ公司股权的收购交易。',
    '分析师报告': '最新的分析报告指出，可再生能源行业预计将在未来几年经历持续增长，投资者应该关注这一领域的投资机会。'
}
example_types = {
    '新闻报道', '财务报道','公司公告','分析师报告'
}

questions = [
    "今日,央行发布公告宣布降低利率，以刺激经济增长。这一降息举措将影响贷款利率，并在未来几个季度内对金融市场产生影响。",
    "公司年度财务报告显示，去年实现了稳步增长的盈利，同时资产负债表呈现强劲的状况。",
    "ABC公司今日发布公告称，已成功完成对XYZ公司股权的收购交易。",
    "最新的分析报告指出，可再生能源行业预计将在未来几年经历持续增长，投资者应该关注这一领域的投资机会。",
    "小明喜欢小新哟！"
]

messages = [
    {"role": "system", "content": "你是金融专家，将文本分类为['新闻报道', '财务报道','公司公告','分析师报告']中的一种，不清楚的分类为'不清楚类别'，下面有示例。"},
]

for key, value in example_data.items():
    messages.append({"role": "user", "content": value})
    messages.append({"role": "assistant", "content": key})


# 向模型提问
for question in questions:
    
    response = client.chat.completions.create(
        model="qwen3:4b",  # 您可以按需更换为其它
        messages=messages + [{"role": "user", "content": f"按照示例的格式，判断以下文本的类型：{question}"}],
    )

    print(response.choices[0].message.content)





