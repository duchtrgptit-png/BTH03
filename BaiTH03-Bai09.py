#9. Loại bỏ phần tử trùng trong list nhưng giữ thứ tự
list_1 = list(map(int, input('Nhập cách số nguyên cách nhau bởi dấu cách: ').split()))
list_2 = []
for num in list_1:
    if num not in list_2:
        list_2.append(num)
print(f'list sau khi loại bỏ phần tử trùng: {list_2}')
