n = int(input())
if n < 1000:
	print(n)

elif 1000 <= n < 5000:
	t = n*0.1
	print(n-t)

elif 5000 <= n < 10000:
	t = n*0.2
	print(n-t)

elif n > 10000:
	t = n*0.25
	print(n-t-500)