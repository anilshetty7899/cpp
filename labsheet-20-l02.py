def preorder(node):
	if node == -1:
		return

	left, right = tree[node]
	print(node,end=" ")
	preorder(left)
	preorder(right)

def inorder(node):
	if node == -1:
		return

	left, right = tree[node]
	inorder(left)
	print(node,end=" ")
	inorder(right)

def postorder(node):
	if node == -1:
		return

	left, right = tree[node]
	postorder(left)
	postorder(right)
	print(node,end=" ")


n = int(input())
tree = {}
for _ in range(n):
	node, left, right = map(int,input().split())
	tree[node] = (left,right)


preorder(1)
print()
inorder(1)
print()
postorder(1)
