import torch
import sys
import openai
import langchain

print("--- 环境检查报告 ---")
print(f"Python 版本: {sys.version}")
print(f"PyTorch 版本: {torch.__version__}")
print(f"CUDA 是否可用: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"当前 GPU: {torch.cuda.get_device_name(0)}")
print("--- 检查完成，你可以开始写代码了 ---")
print(f"OpenAI API 版本: {openai.__version__}")

print(f"LangChain 版本: {langchain.__version__}")