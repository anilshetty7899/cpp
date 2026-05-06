n = int(input())
t = []
price = list(map(int,input().split()))
quantity = list(map(int,input().split()))
for i in range(n):
	temp = price[i]*quantity[i]
	t.append(temp)

total = sum(t)
print(total)