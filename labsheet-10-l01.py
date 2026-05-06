n = int(input())
data = set()
for i in range(n):
	s = input().strip()
	data.add(s)

q = int(input())
for i in range(q):
	query = input().strip()
	if query in data:
		print("Found")
	else:
		print("Not Found")