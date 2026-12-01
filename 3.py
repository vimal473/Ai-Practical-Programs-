# Practical 3: Depth First Search for 8-Puzzle problem
# Plain DFS can go infinitely deep on the 8-puzzle, so a depth limit is used.
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def get_neighbors(state):
    i = state.index(0)
    r, c = divmod(i, 3)
    for name, (dr, dc) in {'Up': (-1, 0), 'Down': (1, 0), 'Left': (0, -1), 'Right': (0, 1)}.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            s = list(state)
            s[i], s[j] = s[j], s[i]
            yield name, tuple(s)

def dfs(start, limit=25):
    stack = [(start, [], {start})]       # (state, moves so far, states on current path)
    expanded = 0
    while stack:
        state, path, seen = stack.pop()
        expanded += 1
        if state == GOAL:
            return path, expanded
        if len(path) >= limit:
            continue
        for move, nxt in get_neighbors(state):
            if nxt not in seen:
                stack.append((nxt, path + [(move, nxt)], seen | {nxt}))
    return None, expanded

def show(state):
    for r in range(3):
        print(' '.join(str(x) if x else '_' for x in state[r*3:r*3+3]))
    print()

if __name__ == "__main__":
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    print("Start state:")
    show(start)
    path, expanded = dfs(start, limit=25)
    if path is None:
        print("No solution found within the depth limit.")
    else:
        print(f"Solution found in {len(path)} moves (nodes expanded: {expanded})")
        print("(DFS does not guarantee the shortest path.)\n")
        for step, (move, st) in enumerate(path, 1):
            print(f"Step {step}: Move blank {move}")
            show(st)
