import time

# Cách 1: Dùng vòng lặp for
start1 = time.time()
tong1 = 0
for i in range(1_000_000):
    tong1 += i
end1 = time.time()

print("Cách 1 - Vòng lặp for:", end1 - start1, "giây")
    
# Cách 2: Dùng hàm sum() có sẵn
start2 = time.time()
tong2 = sum(range(1_000_000))
end2 = time.time()

print("Cách 2 - sum() có sẵn:", end2 - start2, "giây")
