import sys
sys.setrecursionlimit(100000)

n, s = map(int, input().split())
s -= 1
matrix = [list(map(int, input().split())) for _ in range(n)]
visited = [False] * n

def dfs(v):
    visited[v] = True
    for to in range(n):
        if matrix[v][to] == 1 and not visited[to]:
            dfs(to)

dfs(s)
print(sum(visited))
