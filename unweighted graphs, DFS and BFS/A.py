n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]

is_simple = True
for i in range(n):
    if matrix[i][i] != 0:
        is_simple = False
        break
    for j in range(i + 1, n):
        if matrix[i][j] != matrix[j][i]:
            is_simple = False
            break

print("YES" if is_simple else "NO")
