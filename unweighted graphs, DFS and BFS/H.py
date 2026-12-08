from collections import deque

n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
start, finish = map(int, input().split())
start -= 1
finish -= 1

INF = 10**9
dist = [INF] * n
pred = [-1] * n

dist[start] = 0
q = deque([start])

while q:
    v = q.popleft()
    for to in range(n):
        if matrix[v][to] == 1 and dist[to] == INF:
            dist[to] = dist[v] + 1
            pred[to] = v
            q.append(to)

if dist[finish] == INF:
    print(-1)
else:
    print(dist[finish])
    if dist[finish] > 0:
        path = []
        curr = finish
        while curr != -1:
            path.append(curr + 1)
            curr = pred[curr]
        print(*path[::-1])
