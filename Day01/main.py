with open ("input.txt", "r") as f:
    lines = f.readlines()
    for i, line in enumerate(lines):
        l = line.strip()
        lines[i] = int(l)

 
if __name__ == "__main__":
    last = -1
    count_numbers = []
    unique = []
    lines.sort()

    for l in lines:
        if l == last:
            continue
        last = l
        count_numbers.append((lines.count(l), l))

    count_numbers.sort(reverse = True) # Part 1
    #count_numbers.sort(reverse = False) # Part 2

    id1 = count_numbers[0][1]
    id2 = count_numbers[1][1]
    id3 = count_numbers[2][1]

    print("1. ID: ", id1)
    print("2. ID: ", id2)
    print("3. ID: ", id3)
    print(f"Therefore the result is: {id1} * {id2} * {id3} = {id1*id2*id3}")