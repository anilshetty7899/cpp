n,m = list(map(int,input().split()))
arr = list(map(int,input().split()))
s = sum(arr)
final = s % m
print(final)