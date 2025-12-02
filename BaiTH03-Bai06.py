#6. Đảo ngược list
list_1 = list(map(int, input('Nhập vào 1 list cần đảo ngược: ').split()))
list_2 = []
for so in list_1:
    list_2.insert(0,so) #duyệt qua từng số trong list 1 r chèn lần lượt lên vị trí 0
print(f'Danh sách đảo ngược: {list_2}')

