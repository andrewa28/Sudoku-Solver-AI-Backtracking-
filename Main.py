from random import sample


def generate_board(x,y):
    base = 3  # Will generate any size of random sudoku board in O(n^2) time
    side = base * base
    nums = sample(range(1, side + 1), side)  # random numbers
    board = [[nums[(base * (r % base) + r // base + c) % side] for c in range(side)] for r in range(side)]
    rows = [r for g in sample(range(base), base) for r in sample(range(g * base, (g + 1) * base), base)]
    cols = [c for g in sample(range(base), base) for c in sample(range(g * base, (g + 1) * base), base)]
    board = [[board[r][c] for c in cols] for r in rows]

    squares = side * side
    empties = squares * x // y
    for p in sample(range(squares), empties):
        board[p // side][p % side] = 0
    return board


def solve(bo):

    find = find_empty(bo)
    if not find:
        return True
    else:
        row, col = find

    for i in range(1, 10):
        # if i== 3:
        #     pass
        if valid(bo,i, (row, col)):
            bo[row][col] = i

            if solve(bo):
                return True

            bo[row][col] = 0

    return False


def valid(bo, num, pos):
    # Check Row
    for i in range(len(bo[0])):
        if bo[pos[0]][i] == num and pos[1] != i:
            return False

    # Check Column
    for i in range(len(bo[0])):
        if bo[i][pos[1]] == num and pos[0] != i:
            return False

    # Check box
    box_x = pos[1] // 3
    box_y = pos[0] // 3
    # print(pos)
    # print(box_x,box_y)
    for i in range(box_y * 3, box_y*3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if bo[i][j] == num and (i, j) != pos:
                return False
    return True


def print_board(bo):

    for i in range(len(bo)):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - - - ")

        for j in range(len(bo[0])):
            if j % 3 == 0 and j != 0:
                print(" | ",end="")

            if j == 8 :
                print(bo[i][j])
            else:
                print(str(bo[i][j]) + " ", end="")


def find_empty(bo):
    for i in range(len(bo)):
        for j in range(len(bo[0])):
            if bo[i][j] == 0:
                return i, j
    return None






