n = int(input())
length = list(map(int,input().split()))
speed = list(map(int,input().split()))
res = []
for i in range(len(length)):
	temp = length[i]/speed[i]
	res.append(temp)
print(max(res))