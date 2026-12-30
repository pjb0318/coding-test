import sys
S, E, Q = sys.stdin.readline().split()

people = set()
count =0

for line in sys.stdin:
    input_time, input_name = line.split()

    if input_time<= S:
        people.add(input_name)

    elif E <= input_time <= Q and input_name in people:
        count+=1
        people.remove(input_name)


print(count)