n_case = int(input())

from collections import deque


def sol():
    N, M = map(int, input().split())
    priority = deque(list(enumerate(map(int, input().split()))))

    max_priority = max(priority, key=lambda x:x[1])[1]

    idx =0
    while True:
        cur = priority.popleft()

        if cur[1] == max_priority:
            idx +=1
            if cur[0] == M:
                break
            max_priority = max(priority, key=lambda x:x[1])[1]
        else:
            priority.append(cur)

    return idx

for _ in range(n_case):
    print(sol())
