tree = {}
files = set()
n = int(input())
for _ in range(n):
	directory, name = input().split()
	if directory not in tree:
		tree[directory] = []
	tree[directory].append(name)
	files.add(name)

def traverse(node):
	print(node, end=" ")
	if node in tree:
		for child in tree[node]:
			traverse(child)

search = input()
print("file system traversal")
traverse("root")
print()
if search in files:
	print("Found")
else:
	print("Not found")