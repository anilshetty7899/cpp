n = int(input())
arr = list(map(int,input().split()))
res = []
i = 0
j = len(arr)-1
while i < j:
	res.append(arr[i])
	res.append(arr[j])
	i+=1
	j-=1
if i == j:
	res.append(arr[i])
print(res)