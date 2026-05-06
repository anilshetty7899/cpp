import heapq
n, e = map(int,input().split())
graph = [[] for _ in range(n)]
for _ in range(e):
	u,v,w = map(int,input().split())
	graph[u].append((v,w))
	graph[v].append((u,w))

s = int(input())
dist = [float('inf')] * n
dist[s] = 0
pq = [(0,s)]

while pq:
	d, node = heapq.heappop(pq)
	for neighbour, weight in graph[node]:
		new_dist = d + weight

		if new_dist < dist[neighbour]:
			dist[neighbour] = new_dist
			heapq.heappush(pq,(new_dist,neighbour))

print("Shortest distance from source node ", s)
for i in range(n):
	print(i,"->",dist[i])