def dfs(node):
	visited[node] = True
	for neighbor in graph[node]:
		if not visited[neighbor]:
			dfs(neighbor)
n, e = map(int,input().split())
graph = [[] for _ in range(n)]
for _ in range(e):
	u, v = map(int,input().split())
	graph[u].append(v)
	graph[v].append(u)

s, d = map(int,input().split())
visited = [False] * n
dfs(s)
if visited[d]:
	print("Connection Exists")
else:
	print("No")