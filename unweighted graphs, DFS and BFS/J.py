n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]
order = list(map(int, input().split()))

pos = [0] * (n + 1)
for idx, v in enumerate(order):
    pos[v] = idx

is_valid = True
for u, v in edges:
    if pos[u] >= pos[v]:
        is_valid = False
        break

print("YES" if is_valid else "NO")
