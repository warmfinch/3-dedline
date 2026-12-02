import time

lst = list(range(100_000))
start = time.time()
for _ in range(1000):
    lst.pop(0)
print(f"pop(0): {time.time() - start:.6f} сек")

lst = list(range(100_000))
start = time.time()
for _ in range(1000):
    lst.pop()
print(f"pop(): {time.time() - start:.6f} сек")
