INF = 10 ** 9

n = int(input())
cost = list(map(int, input().split()))
m = int(input())
graph = [[] for _ in range(n)]
for _ in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    graph[u].append((v, cost[u]))
    graph[v].append((u, cost[v]))

dist = [INF] * n
visited = [False] * n
dist[0] = 0 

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

    for v, price in graph[u]:
        if dist[u] + price < dist[v]:
            dist[v] = dist[u] + price

print(dist[n - 1] if dist[n - 1] != INF else -1)
