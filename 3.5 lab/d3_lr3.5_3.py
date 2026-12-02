import time
import random

def find_duplicates(arr):
    duplicates = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j] and arr[i] not in duplicates:
                duplicates.append(arr[i])
    return duplicates

arr_5000 = [random.randint(1, 1000) for _ in range(5000)]
start = time.time()
find_duplicates(arr_5000)
time_5000 = time.time() - start

arr_10000 = [random.randint(1, 1000) for _ in range(10000)]
start = time.time()
find_duplicates(arr_10000)
time_10000 = time.time() - start

print(f"5000 элементов: {time_5000:.4f} сек")
print(f"10000 элементов: {time_10000:.4f} сек")
print(f"Время выросло примерно в {time_10000 / time_5000:.2f} раз")