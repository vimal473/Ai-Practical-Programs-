# Practical 4: Depth First Search for Water Jug problem

def water_jug_dfs(cap_a, cap_b, target):
    visited = set()
    path = []

    def dfs(a, b, action):
        if (a, b) in visited:
            return False
        visited.add((a, b))
        path.append(((a, b), action))
        if a == target or b == target:
            return True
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
        for (na, nb), act in moves:
            if dfs(na, nb, act):
                return True
        path.pop()          # backtrack
        return False

    return path if dfs(0, 0, "Start") else None

if __name__ == "__main__":
    cap_a, cap_b, target = 4, 3, 2
    print(f"Jug A = {cap_a}L, Jug B = {cap_b}L, Target = {target}L\n")
    sol = water_jug_dfs(cap_a, cap_b, target)
    if sol is None:
        print("No solution possible.")
    else:
        for i, (state, action) in enumerate(sol):
            print(f"{i:2d}. {action:<18} -> (A={state[0]}, B={state[1]})")
        print(f"\nTarget reached in {len(sol)-1} steps (DFS path, may not be shortest).")
