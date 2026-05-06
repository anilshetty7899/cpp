from collections import deque

def dfs(node):
	visited_dfs[node] = True
	print(node,end=" ")
	for neighbour in graph[node]:
		if not visited_dfs[neighbour]:
			dfs(neighbour)

def bfs(start):
	q = deque([start])
	visited_bfs[start] = True
	while q:
		node = q.popleft()
		print(node,end=" ")
		for neighbour in graph[node]:
			if not visited_bfs[neighbour]:
				visited_bfs[neighbour] = True
				q.append(neighbour)

n, e = map(int,input().split())
graph = [[] for _ in range(n)]
for _ in range(e):
	u, v = map(int,input().split())
	graph[u].append(v)
	graph[v].append(u)


s = int(input())

visited_dfs = [False] * n
visited_bfs = [False] * n
print("BFS Traversal: ",end=" ")
bfs(s)
print()
print("DFS Traversal: ", end=" ")
dfs(s)