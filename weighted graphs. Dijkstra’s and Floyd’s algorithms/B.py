import heapq

tests = int(input())
INF = 2009000999

for _ in range(tests):
    n, m = map(int, input().split())
    neighbors = [[] for _ in range(n)]
    weights = [[] for _ in range(n)]

    for _ in range(m):
        u, v, length = map(int, input().split())
        neighbors[u].append(v)
        weights[u].append(length)

        neighbors[v].append(u)
        weights[v].append(length)

    start = int(input())

    dist = [INF] * n
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > dist[u]:
            continue

        for i in range(len(neighbors[u])):
            v = neighbors[u][i]
            road_len = weights[u][i]

            new_dist = dist[u] + road_len
            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(pq, (new_dist, v))
    print(*dist)
