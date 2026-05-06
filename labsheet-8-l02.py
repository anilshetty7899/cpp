def divide(arr):
	if len(arr)<=1:
		return arr
	mid = len(arr)//2
	left = divide(arr[:mid])
	right = divide(arr[mid:	])
	return merge(left,right)

def merge(l,r):
	sorted = []
	i = j = 0
	while i<len(l) and j<len(r):
		if l[i]<r[j]:
			sorted.append(l[i])
			i+=1
		else:
			sorted.append(r[j])
			j+=1
	sorted.extend(l[i:])
	sorted.extend(r[j:])
	return sorted

d = {}
n = int(input())
for i in range(n):
	a, b = list(map(int,input().split()))
	d[a]=b

c = list(d.keys())
s = divide(c)
sor = s[:10]
print("sorted")
for i in range(len(sor)):
	print(sor[i],d[sor[i]])