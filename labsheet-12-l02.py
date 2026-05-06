n = int(input())
arr = list(map(int,input().split()))
distance = int(input())
for i in range(len(arr)):
	m = arr[i]
	if arr[i]<m:
		m = arr[i]
time = distance/m
print(f"{time:.2f} hours")