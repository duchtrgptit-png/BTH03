#8. Tạo danh sách sản phẩm không trùng SKU
list_1 = [
    ('A', 10),
    ('A', 8),
    ('B', 9),
    ('B', 6),
    ('C', 9),

]
print(f'List ban đầu: {list_1}')
new_list = {}
for sku,qty in list_1:
    new_list[sku] = new_list.get(sku, 0) + qty
print(f'List mới không trùng SKU: {new_list}')
