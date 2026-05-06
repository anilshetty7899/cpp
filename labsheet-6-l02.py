n = int(input())
arr = list(map(int,input().split()))
checksum = int(input())
ans = 0
for i in arr:
	ans = ans ^ i
if ans == checksum:
	print("OK")
else:
	print("ANAMOLY")