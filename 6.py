# Practical 6: Single Player Game (8-Puzzle) using a Heuristic Function
# Uses A* search with the Manhattan-distance heuristic: f(n) = g(n) + h(n)
import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    """Sum of Manhattan distances of every tile from its goal position."""
    total = 0
    for idx, tile in enumerate(state):
        if tile:
            goal_idx = tile - 1
            total += abs(idx // 3 - goal_idx // 3) + abs(idx % 3 - goal_idx % 3)
    return total

def neighbors(state):
    i = state.index(0)
    r, c = divmod(i, 3)
    for name, (dr, dc) in {'Up': (-1, 0), 'Down': (1, 0), 'Left': (0, -1), 'Right': (0, 1)}.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            s = list(state)
            s[i], s[j] = s[j], s[i]
            yield name, tuple(s)

def a_star(start):
    counter = 0
    heap = [(heuristic(start), 0, counter, start)]
    parent = {start: (None, None)}
    best_g = {start: 0}
    while heap:
        f, g, _, state = heapq.heappop(heap)
        if state == GOAL:
            path = []
            while parent[state][0] is not None:
                prev, move = parent[state]
                path.append((move, state))
                state = prev
            return path[::-1]
        for move, nxt in neighbors(state):
            ng = g + 1
            if nxt not in best_g or ng < best_g[nxt]:
                best_g[nxt] = ng
                parent[nxt] = (state, move)
                counter += 1
                heapq.heappush(heap, (ng + heuristic(nxt), ng, counter, nxt))
    return None

def show(state):
    for r in range(3):
        print(' '.join(str(x) if x else '_' for x in state[r*3:r*3+3]))
    print(f"   h = {heuristic(state)}\n")

if __name__ == "__main__":
    start = (1, 2, 3, 5, 6, 0, 7, 8, 4)
    print("Initial state:")
    show(start)
    path = a_star(start)
    print(f"Solved in {len(path)} moves using A* + Manhattan heuristic\n")
    for i, (move, st) in enumerate(path, 1):
        print(f"Move {i}: {move}")
        show(st)
