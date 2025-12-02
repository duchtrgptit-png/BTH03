#17. Chuyển list từ điển thành từ điển tổng hợp
data = [
    {"name": "A", "score": 7},
    {"name": "B", "score": 9},
    {"name": "A", "score": 8},
]
result = {}
for item in data:
    name = item['name']
    score = item['score']
    if name not in result:
        result[name] = []
    result[name].append(score)
print(result)
