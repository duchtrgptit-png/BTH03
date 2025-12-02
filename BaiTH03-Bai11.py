#11. Gộp hai dictionary

dic_1 = {}
for i in range(1):
    age = int(input('Nhập tuổi: '))
    name = input('Nhập tên: ')
    dic_1[name] = age
dic_2 = {}
for i in range(1):
    age = int(input('Nhập tuổi: '))
    name = input('Nhập tên: ')
    dic_2[name] = age
for key,value in dic_2.items():
    if key in dic_1:
        dic_1[key] += value
    else:
        dic_1[key] = value
print(f'2 dic sau khi gộp: {dic_1}')