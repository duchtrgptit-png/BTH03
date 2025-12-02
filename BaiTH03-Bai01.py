#1. Tính tổng phần tử trong list
list_so_nguyen = list(map(int, input('Nhập các số nguyên cách nhau bởi dấu cách: ').split()))
total = sum(list_so_nguyen)
print(f'list số nguyên: {list_so_nguyen}')
print(f'Tổng của list các số nguyên: {total}')
