#16. Sắp xếp dictionary theo giá trị
dic = {}
for i in range(3):
    name = input('Nhập tên: ')
    score = float(input('Nhập điểm: '))
    dic[name] = score
sorted_list = sorted(dic.items(), key=lambda x: x[1], reverse= True)
print(f'Dic đã sắp xếp: {sorted_list}')