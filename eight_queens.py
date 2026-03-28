#!/usr/bin/env python3
"""eight_queens - N-Queens solver."""
import sys
def solve(n):
    solutions=[];board=[-1]*n
    def place(row):
        if row==n:solutions.append(board[:]);return
        for col in range(n):
            if all(board[r]!=col and abs(board[r]-col)!=row-r for r in range(row)):
                board[row]=col;place(row+1)
    place(0);return solutions
def display(solution):
    n=len(solution)
    for row in range(n):
        print("".join("♛ " if solution[row]==col else "· " for col in range(n)))
if __name__=="__main__":
    n=int(sys.argv[1]) if len(sys.argv)>1 else 8
    sols=solve(n);print(f"{n}-Queens: {len(sols)} solutions")
    if sols:
        print(f"\nSolution 1:");display(sols[0])
        if len(sols)>1:print(f"\nSolution 2:");display(sols[1])
