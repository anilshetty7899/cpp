import heapq
n = int(input())
bids = list(map(int,input().split()))
max_heap = []
for i in bids:
	heapq.heappush(max_heap,-i)
print(max_heap)
print(-max_heap[0])