N, M = map(int, input().split())
board= []
count = []

for _ in range(N):
    board.append(input())


def count_repaint(i, j):
    w_start = 0  
    b_start = 0

    for dr in range(8):
        for dc in range(8):
            cur = board[i+dr][j+dc]
            if (dr+ dc)%2 == 0:
                if cur != 'B':
                    b_start +=1
                else:
                    w_start +=1
            else:
                if cur != 'W':
                    b_start +=1
                else:
                    w_start +=1
    return min(w_start, b_start)

#위아래 조정
for i in range(N-7):
    #좌우 조정
    for j in range(M-7):
        #8곱하기 8칸
        count.append(count_repaint(i, j))

print(min(count))