import time
def fac(n):
    # time.sleep(1)
    if n==0:
        return 1
    else:
        return n*fac(n-1)


from functools import lru_cache
@lru_cache(maxsize=None)
def factorial(n):
    # time.sleep(1)
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
    

start = time.perf_counter()
fac(50)
end = time.perf_counter()

diff_normal = end - start

start_lru = time.perf_counter()
factorial(50)
end_lru = time.perf_counter()

diff_lru = end_lru - start_lru

print(f"Normal Time: {diff_normal:.10f} sec")
print(f"LRU Time: {diff_lru:.10f} sec")

