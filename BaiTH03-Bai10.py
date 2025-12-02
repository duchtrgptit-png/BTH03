#10. Tìm phần tử xuất hiện nhiều nhất
list_1 = list(map(int, input('Nhập vào các số nguyên cách nhau bởi dấu cách: ').split()))
#đếm số lần
count_num = {}
for num in list_1:
    if num in count_num:
        count_num[num] += 1
    else:
        count_num[num] = 1
#đếm số xh nhiều
max_count = 0 
max_num = None
for num, count in count_num.items():
    if count > max_count:
        max_count = count
        max_num = num
print(f'Số xuất hiện nhiều nhất là: {max_num}')
print(f'Số lần xuất hiện là: {max_count}')