n = int(input())
arr = list(map(int,input().split()))
key, r = list(map(int,input().split()))
for i in range(len(arr)):
	if arr[i] != key:
		i+=1
	else:
		if i <= r:
			print("valid access")
		else:
			print("invalid access")