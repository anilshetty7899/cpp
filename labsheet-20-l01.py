def preorder(node):
	if node == -1 :
		return

	
	left, right = tree[node]
	print(node,end=" ")
	preorder(left)
	preorder(right)

n = int(input())
tree = {}
for _ in range(n):
	node, left, right = map(int,input().split())
	tree[node] = (left,right)

print("uhwudhwdwfv :")
preorder(1)