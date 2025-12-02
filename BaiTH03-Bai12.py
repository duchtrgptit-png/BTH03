#12. Tạo dictionary đếm ký tự
str_1 = input('Nhập vào 1 chuỗi: ')
dic = {}

for kitu in str_1:
    if kitu in dic:
        dic[kitu] += 1
    else:
        dic[kitu] = 1
print(f'Kí tự {kitu} xuất hiện: {dic} lần')


