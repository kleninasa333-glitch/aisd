INF = 10 ** 9

n, m = map(int, input().split())

dist = [[INF] * n for _ in range(n)]
for i in range(n):
    dist[i][i] = 0

for _ in range(m):
    u, v, w = map(int, input().split())
    u -= 1
    v -= 1
    if w < dist[u][v]:
        dist[u][v] = w
        dist[v][u] = w

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

best_building = 1
min_max_dist = INF

for i in range(n):
    current_max = max(dist[i])

    if current_max < min_max_dist:
        min_max_dist = current_max
        best_building = i + 1

print(best_building)
