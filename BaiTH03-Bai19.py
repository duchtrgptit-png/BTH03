#19. Tìm cặp phần tử có tổng gần nhất với số N

def closest_pair(arr, N):
    best_pair = None
    best_diff = float('inf')

    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            total = arr[i] + arr[j]
            diff = abs(total - N)

            if diff < best_diff:
                best_diff = diff
                best_pair = (arr[i], arr[j])

    return best_pair

arr = [1,3,4,2,3]
N = 5
print(closest_pair(arr,N))