# Practical 7: Two Player Game - Tic-Tac-Toe (Human vs Computer) using a Heuristic Function
# Computer uses Minimax with Alpha-Beta pruning and a heuristic evaluation:
#   heuristic = (open lines for X weighted by count) - (open lines for O weighted by count)

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
COMP, HUMAN = 'X', 'O'

def winner(b):
    for x, y, z in LINES:
        if b[x] != ' ' and b[x] == b[y] == b[z]:
            return b[x]
    return None

def heuristic(b):
    """Score from the computer's (X) point of view."""
    score = 0
    for line in LINES:
        cells = [b[i] for i in line]
        if HUMAN not in cells:
            score += {0: 0, 1: 1, 2: 10, 3: 100}[cells.count(COMP)]
        if COMP not in cells:
            score -= {0: 0, 1: 1, 2: 10, 3: 100}[cells.count(HUMAN)]
    return score

def minimax(b, depth, alpha, beta, maximizing):
    w = winner(b)
    if w == COMP:  return 1000 - depth
    if w == HUMAN: return depth - 1000
    if ' ' not in b: return 0
    if depth >= 6: return heuristic(b)          # depth cut-off -> use heuristic
    if maximizing:
        best = -10**9
        for i in range(9):
            if b[i] == ' ':
                b[i] = COMP
                best = max(best, minimax(b, depth + 1, alpha, beta, False))
                b[i] = ' '
                alpha = max(alpha, best)
                if beta <= alpha: break
        return best
    best = 10**9
    for i in range(9):
        if b[i] == ' ':
            b[i] = HUMAN
            best = min(best, minimax(b, depth + 1, alpha, beta, True))
            b[i] = ' '
            beta = min(beta, best)
            if beta <= alpha: break
    return best

def computer_move(b):
    best_score, best_move = -10**9, None
    for i in range(9):
        if b[i] == ' ':
            b[i] = COMP
            s = minimax(b, 1, -10**9, 10**9, False)
            b[i] = ' '
            if s > best_score:
                best_score, best_move = s, i
    return best_move

def draw(b):
    print()
    for r in range(3):
        print(' ' + ' | '.join(b[r*3:r*3+3]))
        if r < 2: print('---+---+---')
    print()

def play():
    b = [' '] * 9
    print("Tic-Tac-Toe: You are O, Computer is X. Positions are numbered 1-9:")
    draw([str(i) for i in range(1, 10)])
    turn = 'H' if input("Do you want to go first? (y/n): ").lower().startswith('y') else 'C'
    while True:
        if turn == 'H':
            try:
                pos = int(input("Your move (1-9): ")) - 1
            except ValueError:
                print("Enter a number 1-9."); continue
            if not 0 <= pos <= 8 or b[pos] != ' ':
                print("Invalid / occupied position."); continue
            b[pos] = HUMAN
        else:
            pos = computer_move(b)
            b[pos] = COMP
            print(f"Computer plays at {pos + 1}")
        draw(b)
        w = winner(b)
        if w:
            print("You win!" if w == HUMAN else "Computer wins!"); break
        if ' ' not in b:
            print("It's a draw!"); break
        turn = 'C' if turn == 'H' else 'H'

if __name__ == "__main__":
    play()
