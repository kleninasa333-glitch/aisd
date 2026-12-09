INF = 10 ** 9

n = int(input())
start, end = map(int, input().split())
start -= 1
end -= 1
r = int(input())

buses = [[] for _ in range(n)]
for _ in range(r):
    u, t_out, v, t_in = map(int, input().split())
    buses[u - 1].append((t_out, v - 1, t_in))

min_time = [INF] * n
visited = [False] * n
min_time[start] = 0

for _ in range(n):
    u = -1
    best_t = INF
    for i in range(n):
        if not visited[i] and min_time[i] < best_t:
            best_t = min_time[i]
            u = i

    if u == -1:
        break

    visited[u] = True

    for t_out, v, t_in in buses[u]:
        if t_out >= min_time[u]:
            if t_in < min_time[v]:
                min_time[v] = t_in

print(min_time[end] if min_time[end] != INF else -1)
