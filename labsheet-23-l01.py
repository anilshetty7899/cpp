cart = []
n = int(input())
for _ in range(n):
	item, price = input().split()
	cart.append((item,int(price)))

discount = {}
d = int(input())
for _ in range(d):
	item, percent = input().split()
	discount[item] = int(percent)

total = 0 

for item, price in cart:
	if item in discount:
		price = price - (price * discount[item] // 100)

	print(item, price)
	total+=price
print("total price = ", total)