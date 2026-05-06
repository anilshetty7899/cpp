def factorial(n):
	fact = 1
	for i in range(1,n+1):
		fact *=i
	return fact

def selection(a,b):
	q = factorial(a)
	w = factorial(b)
	temp = a-b
	e = factorial(temp)
	se = q/(w*e)
	return se

def prob(n,d,k,r):
	z = selection(d,r)
	t1 = n-d
	t2 = k-r
	x = selection(t1,t2)
	c = selection(n,k)
	p = (z*x)/c
	print(f"{p:.6f}")

n, d, k, r = list(map(int,input().split()))
prob(n,d,k,r)