import json

d = {"name": "Alice", "age": 30, "gender": "female"}

s = json.dumps(d, ensure_ascii=False)
print(str(d))
print(s)


l = [
    {"name": "Alice", "age": 30, "gender": "female"},
    {"name": "Alice", "age": 30, "gender": "female"},
    {"name": "Alice", "age": 30, "gender": "female"},
]
print(str(l))
s = json.dumps(l, ensure_ascii=False)
print(s)


json_str = '{"name": "Alice", "age": 30, "gender": "female"}'
json_list_str = '[{"name": "Alice", "age": 30, "gender": "female"}, {"name": "Alice", "age": 30, "gender": "female"}, {"name": "Alice", "age": 30, "gender": "female"}]'

res_dict = json.loads(json_str)
res_list = json.loads(json_list_str)
print(res_dict,type(res_dict))
print(res_list,type(res_list))