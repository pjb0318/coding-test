n = int(input())
count = 0

def check_group(data):
    visited = [False] * 26
    cur = None
    
    while data:
        ch = data.pop()
        chck = ord(ch) - ord('a')

        if cur != ch and visited[chck]:
            return 0

        cur = ch
        visited[chck] = True

    return 1  # 끝까지 안 걸리고 다 비웠으면 그룹 단어!

for _ in range(n):
    input_data = list(input())
    count += check_group(input_data)

print(count)