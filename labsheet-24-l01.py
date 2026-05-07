n = int(input())
sr,sc = map(int,input().split())
er,ec = map(int,input().split())
if sr == er and sc == ec:
	print(0)
elif sr == er or sc == ec:
	print(1)
else:
	print(2)