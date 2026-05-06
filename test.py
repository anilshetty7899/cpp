# tree structure
tree = {}

# hash table for quick search
files = set()

# input
n = int(input())

for _ in range(n):
    directory, file_name = input().split()

    # add to tree
    if directory not in tree:
        tree[directory] = []

    tree[directory].append(file_name)

    # add to hash table
    files.add(file_name)


# preorder traversal
def traverse(node):
    print(node, end=" ")

    if node in tree:
        for child in tree[node]:
            traverse(child)


# search file
search_file = input().strip()

# output
print("File System Traversal")
traverse("root")

print()

if search_file in files:
    print("File Found")
else:
    print("File Not Found")