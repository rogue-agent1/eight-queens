#!/usr/bin/env python3
"""Eight queens puzzle — find all solutions using backtracking."""
import sys
def solve_nqueens(n=8):
    solutions = []; board = [-1]*n
    def safe(row, col):
        for r in range(row):
            if board[r] == col or abs(board[r]-col) == abs(r-row): return False
        return True
    def place(row):
        if row == n: solutions.append(board[:]); return
        for col in range(n):
            if safe(row, col): board[row] = col; place(row+1); board[row] = -1
    place(0); return solutions
def render(sol):
    n = len(sol)
    for r in range(n):
        print("  " + " ".join("♛" if sol[r]==c else "·" for c in range(n)))
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    sols = solve_nqueens(n)
    print(f"{n}-Queens: {len(sols)} solutions")
    if sols:
        print(f"\nFirst solution:")
        render(sols[0])
        if len(sols) > 1:
            print(f"\nLast solution:")
            render(sols[-1])
