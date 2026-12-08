    import sys
    sys.setrecursionlimit(100000)
    
    n = int(input())
    matrix = [list(map(int, input().split())) for _ in range(n)]
    color = [0] * n
    cycle = False
    
    def dfs(v):
        global cycle
        color[v] = 1
        for to in range(n):
            if matrix[v][to] == 1:
                if color[to] == 0:
                    dfs(to)
                elif color[to] == 1:
                    cycle = True
        color[v] = 2
    
    for i in range(n):
        if color[i] == 0:
            dfs(i)
    
    print(1 if cycle else 0)
