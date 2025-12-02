list_chuoi = list(map(int,input('Hãy nhập các chuỗi cách nhau bởi dấu cách: ').split()))
count = 0
input_chuoi = int(input('Hãy nhập chuỗi cần đếm: '))
for chuoi in list_chuoi:
    
    if input_chuoi == chuoi:
        count += 1
    
    
print(f'Chuỗi {input_chuoi} xuất hiện: {count} lần')
# ở đoạn list_chuoi là số nguyên và input_chuoi là str nên kh đúng cần chuyển input về int