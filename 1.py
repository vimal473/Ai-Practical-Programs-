# Practical 1: Breadth First Search for 8-Puzzle problem
from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)   # 0 = blank tile

def get_neighbors(state):
    """Generate all states reachable by moving the blank tile once."""
    i = state.index(0)
    r, c = divmod(i, 3)
    moves = {'Up': (-1, 0), 'Down': (1, 0), 'Left': (0, -1), 'Right': (0, 1)}
    for name, (dr, dc) in moves.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            s = list(state)
            s[i], s[j] = s[j], s[i]
            yield name, tuple(s)

def bfs(start):
    queue = deque([start])
    parent = {start: (None, None)}
    while queue:
        state = queue.popleft()
        if state == GOAL:
            path = []
            while parent[state][0] is not None:
                prev, move = parent[state]
                path.append((move, state))
                state = prev
            return path[::-1], len(parent)
        for move, nxt in get_neighbors(state):
            if nxt not in parent:
                parent[nxt] = (state, move)
                queue.append(nxt)
    return None, len(parent)

def show(state):
    for r in range(3):
        print(' '.join(str(x) if x else '_' for x in state[r*3:r*3+3]))
    print()

def solvable(state):
    arr = [x for x in state if x]
    inv = sum(1 for i in range(len(arr)) for j in range(i+1, len(arr)) if arr[i] > arr[j])
    return inv % 2 == 0

if __name__ == "__main__":
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    print("Start state:")
    show(start)
    if not solvable(start):
        print("This puzzle is not solvable.")
    else:
        path, explored = bfs(start)
        print(f"Solution found in {len(path)} moves (states generated: {explored})\n")
        for step, (move, st) in enumerate(path, 1):
            print(f"Step {step}: Move blank {move}")
            show(st)
