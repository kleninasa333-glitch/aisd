n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]

sources = []
sinks = []

for i in range(n):
    if sum(matrix[i]) == 0:
        sinks.append(i + 1)

    in_degree = sum(matrix[row][i] for row in range(n))
    if in_degree == 0:
        sources.append(i + 1)

print(len(sources))
for v in sources:
    print(v)

print(len(sinks))
for v in sinks:
    print(v)

