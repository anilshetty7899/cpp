n = int(input())
r, c = map(int,input().split())

for i in range(n):
	if i!=c:
		print(r,i)
for i in range(n):
	if i!=r:
		print(i,c)