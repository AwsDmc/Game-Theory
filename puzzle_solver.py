import random
import sys

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((-1, 0), (0, -1), (0, 1), (1, 0)):
        r, c = row + dr, col + dc
        if r < 0 or r > 2 or c < 0 or c > 2:
            continue
        target = r * 3 + c
        new = list(state)
        new[blank], new[target] = new[target], new[blank]
        yield tuple(new)

def is_solvable(state):
    tiles = [t for t in state if t != 0]
    count = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                count+=1
    return count % 2 == 0

def solve(start):
    stack = [start]
    parent = {start: None}
    while stack:
        state = stack.pop()
        if state == GOAL:
            path = []
            while state != start:
                path.append(state)
                state = parent[state]
            return path[::-1]
        for board in neighbors(state):
            if board not in parent:
                parent[board] = state
                stack.append(board)

def print_board(state):
    for i in (0, 3, 6):
        print(*state[i:i+3])

if len(sys.argv) > 2:
    start = tuple(int(x) for x in sys.argv[1:])
else:
    start = tuple(random.sample(range(9), 9))

print("Initial state of the puzzle:")
print_board(start)
print("Solving the puzzle...")

if is_solvable(start):
    path = solve(start)
    print(f"Solution found in {len(path)} steps.")
    for i in range(len(path)):
        print(f"Step {i + 1}:")
        print_board(path[i])
else:
    print("Puzzle is unsolvable!")