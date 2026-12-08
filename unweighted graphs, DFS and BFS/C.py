n, m = map(int, input().split())
uni = set()

for _ in range(m):
    u, v = map(int, input().split())
    if u != v:
        uni.add((min(u, v), max(u, v)))

if len(uni) == n * (n - 1) // 2:
    print("YES")
else:
    print("NO")

