n, e = map(int,input().split())

matrix = [[0] * n for _ in range(n)]

adj_list = [[] for _ in range(n)]

for _ in range(e):
    u, v = map(int,input().split())
    matrix[u][v] = 1
    matrix[v][u] = 1

    adj_list[u].append(v)
    adj_list[v].append(u)


print("Adjacency matrix")
for rows in matrix:
    print(*rows)

print()
print("Adjacency list")
for i in range(n):
    print(i,"->",*adj_list[i])