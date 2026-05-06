n, m = list(map(int,input().split()))
arr = []
for i in range(n):
	a, b = list(map(int,input().split()))
	t = pow(a,b,m)
	arr.append(t)

total = sum(arr)
final = total%m
print(final)