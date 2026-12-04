n = int(input().strip())

total = 0
for i in range(1, n + 1):
    for j in range(1, n + 1):
        total += i * j
print(total)        