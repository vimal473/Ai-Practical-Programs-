# Practical 2: Breadth First Search for Water Jug problem
from collections import deque

def water_jug_bfs(cap_a, cap_b, target):
    start = (0, 0)
    queue = deque([start])
    parent = {start: (None, "Start")}
    while queue:
        a, b = queue.popleft()
        if a == target or b == target:
            path = []
            cur = (a, b)
            while cur is not None:
                prev, action = parent[cur]
                path.append((cur, action))
                cur = prev
            return path[::-1]
        pour_ab = min(a, cap_b - b)
        pour_ba = min(b, cap_a - a)
        moves = [
            ((cap_a, b), f"Fill Jug A ({cap_a}L)"),
            ((a, cap_b), f"Fill Jug B ({cap_b}L)"),
            ((0, b), "Empty Jug A"),
            ((a, 0), "Empty Jug B"),
            ((a - pour_ab, b + pour_ab), "Pour A -> B"),
            ((a + pour_ba, b - pour_ba), "Pour B -> A"),
        ]
        for state, action in moves:
            if state not in parent:
                parent[state] = ((a, b), action)
                queue.append(state)
    return None

if __name__ == "__main__":
    cap_a, cap_b, target = 4, 3, 2
    print(f"Jug A = {cap_a}L, Jug B = {cap_b}L, Target = {target}L\n")
    sol = water_jug_bfs(cap_a, cap_b, target)
    if sol is None:
        print("No solution possible.")
    else:
        for i, (state, action) in enumerate(sol):
            print(f"{i:2d}. {action:<18} -> (A={state[0]}, B={state[1]})")
        print(f"\nTarget reached in {len(sol)-1} steps.")
