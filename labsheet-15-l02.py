def build_lsp(pattern):
	lsp = [0] * len(pattern)
	j = 0
	for i in range(1,len(pattern)):
		while j > 0 and pattern[i] != pattern[j]:
			j = lsp[j-1]
		if pattern[i] == pattern[j]:
			j+=1
		lsp[i] = j
	return lsp

def kmp_search(text,pattern):
	lsp = build_lsp(pattern)
	j = 0
	res = []
	for i in range(len(text)):
		while j > 0 and text[i] != pattern[j]:
			j = lsp[j-1]
		if text[i] == pattern[j]:
			j+=1
		if j == len(pattern):
			res.append(i-j+1)
			j = lsp[j-1]
	return res

t = input().strip()
p = input().strip()

ans = kmp_search(t,p)

if ans:
	print(*ans)
else:
	print("Not found")