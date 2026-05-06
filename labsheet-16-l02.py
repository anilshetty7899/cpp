import heapq
n = int(input())
bids = list(map(int,input().split()))
max_heap = []
for i in bids:
	heapq.heappush(max_heap,-i)

highest = heapq.heappop(max_heap)
print(f"Highest bid: {-highest}")
print("Next Highest Bid:", -max_heap[0])