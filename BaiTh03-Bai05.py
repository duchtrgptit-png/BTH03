#5. Chuyển list sang set
list_1 = list(map(int, input('Nhập các số nguyên cách nhau bởi dấu cách: ').split()))
print(f'Danh sách có phần tử trùng:{list_1} ')
print('Sau khi loại bỏ phần tử trùng:', set(list_1)) 