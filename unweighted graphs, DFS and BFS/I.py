from collections import deque

n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

x1, y1, x2, y2 = x1 - 1, y1 - 1, x2 - 1, y2 - 1

INF = 10**9
dist = [[INF] * n for _ in range(n)]
pred = [[None] * n for _ in range(n)]

dist[x1][y1] = 0
q = deque([(x1, y1)])

moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
         (1, -2), (1, 2), (2, -1), (2, 1)]

while q:
    x, y = q.popleft()
    if (x, y) == (x2, y2):
        break
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < n and 0 <= ny < n and dist[nx][ny] == INF:
            dist[nx][ny] = dist[x][y] + 1
            pred[nx][ny] = (x, y)
            q.append((nx, ny))

print(dist[x2][y2])
path = []
curr = (x2, y2)
while curr is not None:
    path.append((curr[0] + 1, curr[1] + 1))
    curr = pred[curr[0]][curr[1]]

for px, py in path[::-1]:
    print(px, py)
