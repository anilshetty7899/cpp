pattern = input()
lps = [0] * len(pattern)
j = 0 
for i in range(1,len(pattern)):
	while j > 0 and pattern[i] != pattern[j]:
		j = lps[j-1]
	if pattern[i] == pattern[j]:
		j+=1
	lsp[i] = j

print(*lps)