# 최댓값 M

n = int(input())

nscore = list(map(int, input().split()))
maxs = max(nscore)

for i in range(n):
    nscore[i] = nscore[i]/maxs*100

avg = sum(nscore)/n
print(avg)
