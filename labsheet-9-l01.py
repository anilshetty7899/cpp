n = int(input())
arr = list(map(int,input().split()))
key = int(input())
for i in range(len(arr)):
	if arr[i] != key:
		i+=1
	else:
		print(i)