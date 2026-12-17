with open("inputshort.txt", "r") as f:
    lines = f.readlines()

colors = "roygbv"

for line in lines:
    pattern = []
    for i, char in enumerate(line):
        if char in colors:
            pattern.append((char, i))
        else:
            pattern.append(("x", i))

    # Check for the patterns with only 1 color
    cleaned = [x for x in pattern if x[0] != "x"]
    if len(cleaned) < 1:
        pattern = ["r"]
    elif len(cleaned) == 1:
        pattern = [cleaned[0][0]]





    print(f"Line: {line.strip()} has pattern: {pattern}")