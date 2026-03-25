import openai as OpenAI
import os
import numpy as np

# 向量 与 余弦相识度


def get_dot(vec1, vec2):
    # 计算两个向量的点积
    if len(vec1) != len(vec2):
        raise ValueError("两个向量的维度必须相同")
    return sum(a * b for a, b in zip(vec1, vec2))


def get_norm(vec):
    # 计算向量的模长
    return np.sqrt(sum(a * a for a in vec))


def cosine_similarity(vec1, vec2):
    # 计算两个向量的余弦相似度
    return get_dot(vec1, vec2) / (get_norm(vec1) * get_norm(vec2))



if __name__ == "__main__":
    vec_1 = [0.5,0.5,0.5]
    vec_2 = [0.7,0.7,0.7]
    vec_3 = [0.7,0.5,0.7]
    vec_4 = [-0.6, 0.5, -0.6]

    print("12", cosine_similarity(vec_1, vec_2))
    print("13", cosine_similarity(vec_1, vec_3))
    print("14", cosine_similarity(vec_1, vec_4))