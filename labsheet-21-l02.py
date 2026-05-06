tree = {}
files = set()
n = int(input())
for _ in range(n):
	operation = input().split()
	if operation[0] == "CREATE":
		directory = operation[1]
		file_name = operation[2]

		if directory not in tree:
			tree[directory] = []
		tree[directory].append(file_name)
		files.add(file_name)
		print()
		print("File Created")

	elif operation[0] == "DELETE":
		file_name = operation[1]
		if file_name in files:
			files.remove(file_name)

			for directory in tree:
				if file_name in tree[directory]:
					tree[directory].remove(file_name)
			print("File Deleted")
		else:
			print("File not Found")

	elif operation[0] == "FIND":
		file_name = operation[1]
		if file_name in files:
			print("File Exists")
		else:
			print("file not found")