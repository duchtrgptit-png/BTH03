#20. Ma trận dưới dạng list lồng nhau
matrix = [
   [1,2,3],
   [4,5,6],
   [7,8,9]
]
main = sum(matrix[i][i] for i in range(len(matrix)))
print(f'Tổng đường chéo chính: {main}')
n = len(matrix)
anti = sum(matrix[i][n-1-i] for i in range(n))
print(f'Tổng đường chéo phụ: {anti}')
matrix_tuple = tuple(tuple(row) for row in matrix)
print(f'Matrix mới: {matrix_tuple}')
