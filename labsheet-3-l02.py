a, b, p, n = list(map(int,input().split()))
m = pow(a,b,p)
if m%n == 0:
	print("Divisible")
else:
	print("Not Divisible")