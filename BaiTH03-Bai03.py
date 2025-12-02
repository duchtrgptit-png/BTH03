#3. Tìm phần tử lớn nhất
list_so_nguyen = list(map(int, input(f'Nhập các số nguyên cách bởi dấu cách: ').split()))
max_num = list_so_nguyen[0] # k gán max_num = 0
for so_nguyen in list_so_nguyen:
    if so_nguyen > max_num:
        max_num = so_nguyen
print(f'Số lớn nhất trong list các số nguyên là: {max_num}')