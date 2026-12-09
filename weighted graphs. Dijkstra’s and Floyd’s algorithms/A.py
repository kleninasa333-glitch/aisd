INF = 10 ** 9

n, s, f = map(int, input().split())
s -= 1
f -= 1

graph = []
for _ in range(n):
    graph.append(list(map(int, input().split())))

dist = [INF] * n
visited = [False] * n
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
        if graph[u][v] != -1:  # если ребро из u в v существует
            if dist[u] + graph[u][v] < dist[v]:
                dist[v] = dist[u] + graph[u][v]

if dist[f] == INF:
    print(-1)
else:
    print(dist[f])
