from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from langchain_community.llms.tongyi import Tongyi

# few-shot示例模板
example_template = PromptTemplate.from_template("单词：{word}，反义词：{antonym}")

examples_data = [
    {"word": "高兴", "antonym": "难过"},
    {"word": "大", "antonym": "小"},
    {"word": "上", "antonym": "下"},
    {"word": "快", "antonym": "慢"},
]


FStemplate = FewShotPromptTemplate(
    example_prompt=example_template,  # 示例数据模板
    examples=examples_data,  # 示例数据 [dict]
    prefix="告知我单词的反义词，我提供如下示例：",  # 前缀
    suffix="基于前面的示例告诉我，{input_word}的反义词是什么？",  # 后缀
    input_variables=["input_word"],  # 声明变量名
)


prompt_text = FStemplate.invoke(input={"input_word": "左"}).to_string()

print(prompt_text)



model = Tongyi(model="qwen-max")
response = model.invoke(prompt_text)
print(response)