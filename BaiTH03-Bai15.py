#15. Lọc phần tử theo điều kiện
list_1 = [1,2,4,10,11,13,46,12,14,16]
list_2 = []
for so_nguyen in list_1:
    if so_nguyen > 10 and so_nguyen % 2 == 0:
        list_2.append(so_nguyen)
    else:
        continue
print(f'List mới sau khi đã lọc: {list_2}')