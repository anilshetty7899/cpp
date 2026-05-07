import threading
highest = 0
lock = threading.Lock()
def bid(value):
	global highest
	with lock:
		if value > highest:
			highest = value

n = int(input())
threads = []

for _ in range(n):
	value = int(input())
	t = threading.Thread(target=bid,args=(value, ))
	threads.append(t)
	t.start()

for t in threads:
	t.join()

print("Highest Bid = ", highest)