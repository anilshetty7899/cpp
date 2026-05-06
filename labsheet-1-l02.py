n = int(input())
arr = []
for i in range(n):
	a , b = list(map(int,input().split()))
	t = a - (a*(b/100))
	arr.append(t)

total = sum(arr)

if 500 < total < 1000 :
	t2 = total-(total*0.1)
	print(t2)
elif total > 1000:
	t2 = total - 150
	print(t2)