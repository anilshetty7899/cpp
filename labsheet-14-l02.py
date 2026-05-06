n = input()
a = input()
count = 0
for i in range(len(n)-len(a)+1):
	if n[i:i+len(a)] == a:
		count+=1
print(count)