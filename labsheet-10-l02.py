n = int(input())
books = {}
for _ in range(n):
	name, book_id = input().split()
	books[name] = int(book_id)

q = int(input())
for _ in range(q):
	query = input().strip()
	if query in books:
		print(books[query])
	else:
		print("Not found")