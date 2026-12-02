with open("input.txt") as f:
    line = f.readline()
steps = 0
cur_pos = 0
way = "roygbv"

def sort_input(line: str):
    new_input = ""
    cur_char = "r"
    index = way.index(cur_char)
    for i in range(6):
        count = line.count(cur_char)
        new_input += cur_char * count
        index = (index - 1) % 6
        cur_char = way[index]
    return new_input
line = sort_input(line)

for i in line:
    for j in range(6):
        steps += 1
        cur_pos = (cur_pos + 1) % 6
        if i == way[cur_pos]:
            break

print(steps)