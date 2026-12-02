import time

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

data = list(range(10_000_001))
target = -1

start = time.time()
binary_search(data, target)
print(f"Бинарный поиск: {time.time() - start:.6f} сек")

start = time.time()
target in data
print(f"Линейный поиск (in): {time.time() - start:.6f} сек")