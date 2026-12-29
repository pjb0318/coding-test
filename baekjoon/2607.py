n = int(input())
words = [input() for _ in range(n)]

counts = []
answer = 0 

# 옮겨 옮겨
for word in words:
    count = {}
    for c in word:
        count[c] = count.get(c, 0) + 1
    counts.append(count)

p = counts[0]
p_sum = sum(abs(v) for v in p.values())

for x in counts[1:]:
    s = 0
    for c in p.keys() | x.keys():
        diff = p.get(c, 0) - x.get(c, 0)
        s += abs(diff)
    x_sum = sum(abs(v) for v in x.values())
    if (s<=1) or (s==2 and p_sum==x_sum):
        answer += 1

print(answer)