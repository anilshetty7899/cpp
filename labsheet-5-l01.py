def factorial(n):
	fact = 1
	for i in range(1,n+1):
		fact *= i
	return fact

def selection(a,b):
	n = factorial(a)
	k = factorial(b)
	temp = a-b
	w = factorial(temp)
	ans = n/(k*w)
	return ans

def prob(k,r):
	t1 = selection(13,r)
	t = k-r
	t2 = selection(39,t)
	t3 = selection(52,k)
	p = (t1*t2)/t3
	print(f"{p:.6f}")

k, r = list(map(int,input().split()))
prob(k,r)