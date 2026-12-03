with open("input.txt", "r") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

def check_for_trees(lines: list[str]):
    x = 0
    y = 0
    trees = []

    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char == "#":
                trees.append((x, y))
            x += 1
        y += 1
        x = 0

    return trees

def count_squares(trees: list[tuple[int, int]]):
    count = 0
    squares = []

    for i, tree in enumerate(trees):
        matching_x = []
        matching_y = []
        for j, other_tree in enumerate(trees):
            if tree[0] == other_tree[0] and i != j:
                matching_x.append(other_tree)
            if tree[1] == other_tree[1] and i != j:
                matching_y.append(other_tree)

        for x_tree in matching_x:
            for y_tree in matching_y:
                if (y_tree[0], x_tree[1]) in trees and x_tree[1] - tree[1] == y_tree[0] - tree[0]:
                    if (y_tree[0], x_tree[1]) != tree:
                        new_square = [tree, x_tree, y_tree, (y_tree[0], x_tree[1])]
                        square = sorted(new_square)
                        if(square not in squares):
                            squares.append(square)
                            count += 1
    return count



trees = check_for_trees(lines)
count = count_squares(trees)
print(count)