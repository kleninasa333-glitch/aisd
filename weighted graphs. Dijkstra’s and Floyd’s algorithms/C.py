INF = 10 ** 9

n, s, f = map(int, input().split())
s -= 1
f -= 1

graph = [list(map(int, input().split())) for _ in range(n)]

dist = [INF] * n
visited = [False] * n
parent = [-1] * n  

dist[s] = 0

for _ in range(n):
    u = -1
    min_d = INF
    for i in range(n):
        if not visited[i] and dist[i] < min_d:
            min_d = dist[i]
            u = i

    if u == -1:
        break

    visited[u] = True

    for v in range(n):
        if graph[u][v] != -1:
            if dist[u] + graph[u][v] < dist[v]:
                dist[v] = dist[u] + graph[u][v]
                parent[v] = u

if dist[f] == INF:
    print(-1)
else:
    path = []
    curr = f
    while curr != -1:
        path.append(curr + 1)
        curr = parent[curr]
    print(*path[::-1])
