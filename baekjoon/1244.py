def turn_switch(n):
    state[n] = 1 - state[n]

def print_result():
    for i in range(0, len(state), 20):
        print(*state[i:i+20])

# 스위치 정보
n_switch = int(input())
state = list(map(int, input().split()))

# 학생 정보
n_student = int(input())
students = [tuple(map(int, input().split())) for _ in range(n_student)]

for gender, number in students:

    #남학생
    if gender == 1:
        for i in range(number, n_switch + 1, number):
            turn_switch(i-1)
    #여학생
    else:
        idx = number - 1
        k = 1
        while idx - k >= 0 and idx + k < n_switch and state[idx - k] == state[idx + k]:
            k += 1

        for i in range(idx - k + 1, idx + k):
            turn_switch(i)



# 결과 출력
print_result()