#4. Kiểm tra phần tử có trong tuple hay không

tuple_1 = tuple(input('Hãy nhập 1 vài giá trị bất kì cách bởi dấu cách: ').split())
gia_tri_ktra = input('Nhập giá trị cần kiểm tra: ')
for gia_tri in tuple_1:
    if gia_tri_ktra != gia_tri:
        continue
    else:
        print(f'giá trị {gia_tri_ktra} có ở trong tuple')
        break