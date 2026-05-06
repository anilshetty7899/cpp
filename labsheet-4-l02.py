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

a, b = list(map(int,input().split()))
print(selection(a,b))