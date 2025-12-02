#14. Tìm giá trị trung bình của list tuple
list_1 = [(2,4),(3,6),(7,-1)]
aver_x = sum(x for x, y in list_1) / len(list_1)
aver_y = sum(y for x, y in list_1) / len(list_1)
print(f'Trung bình của x là: {aver_x}')
print(f'Trung bình của y là: {aver_y}')
