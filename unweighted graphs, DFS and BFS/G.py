import sys
sys.setrecursionlimit(100000)

n, m = map(int, input().split())
if m != n - 1:
    print("NO")
    sys.exit()

graph = {i: [] for i in range(1, n + 1)}
for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

visited = [False] * (n + 1)

def dfs(v):
    visited[v] = True
    for to in graph[v]:
        if not visited[to]:
            dfs(to)

dfs(1)
print("YES" if all(visited[1:]) else "NO")
