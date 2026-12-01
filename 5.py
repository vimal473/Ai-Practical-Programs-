# Practical 5: Tower of Hanoi

moves = 0

def hanoi(n, source, target, auxiliary):
    global moves
    if n == 0:
        return
    hanoi(n - 1, source, auxiliary, target)
    moves += 1
    print(f"Move {moves}: Move disk {n} from {source} to {target}")
    hanoi(n - 1, auxiliary, target, source)

if __name__ == "__main__":
    n = int(input("Enter number of disks: "))
    hanoi(n, 'A', 'C', 'B')
    print(f"\nTotal moves = {moves} (minimum = 2^{n} - 1 = {2**n - 1})")
