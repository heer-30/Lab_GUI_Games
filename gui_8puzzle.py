import tkinter as tk
from tkinter import messagebox
import heapq
import time

# 8-Puzzle Solver using Greedy Best-First Search
def heuristic(state, goal):
    return sum(s != g and s != 0 for s, g in zip(state, goal))  # Misplaced tiles heuristic

def get_neighbors(state):
    neighbors = []
    zero_idx = state.index(0)
    moves = {
        0: [1, 3], 1: [0, 2, 4], 2: [1, 5],
        3: [0, 4, 6], 4: [1, 3, 5, 7], 5: [2, 4, 8],
        6: [3, 7], 7: [4, 6, 8], 8: [5, 7]
    }
    
    for move in moves[zero_idx]:
        new_state = list(state)
        new_state[zero_idx], new_state[move] = new_state[move], new_state[zero_idx]
        neighbors.append(tuple(new_state))
    
    return neighbors

def solve_puzzle():
    start = get_board_values(initial_entries)
    goal = get_board_values(goal_entries)
    
    if start is None or goal is None:
        messagebox.showerror("Error", "Please enter 8 numbers. One tile must be empty.")
        return
    
    pq = [(heuristic(start, goal), start)]  # Priority queue
    visited = set()
    path = {}
    iterations = 0
    
    while pq:
        _, state = heapq.heappop(pq)
        iterations += 1
        
        if state == goal:
            solution = []
            while state in path:
                solution.append(state)
                state = path[state]
            solution.append(start)
            solution.reverse()
            animate_solution(solution)
            messagebox.showinfo("Solution Found", f"Solved in {iterations} iterations")
            return
        
        visited.add(state)
        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                heapq.heappush(pq, (heuristic(neighbor, goal), neighbor))
                path[neighbor] = state
    
    messagebox.showerror("No Solution", "No valid solution found.")

def get_board_values(entries):
    values = []
    for entry in entries:
        val = entry.get()
        if val == "":
            values.append(0)  # Assign empty tile as 0
        else:
            try:
                values.append(int(val))
            except ValueError:
                return None
    
    if len(set(values)) != 9 or any(v < 0 or v > 8 for v in values):
        return None
    return tuple(values)

def animate_solution(solution):
    for state in solution:
        update_board(state)
        root.update()
        time.sleep(0.8)

def update_board(state):
    for i, val in enumerate(state):
        if val == 0:
            board_labels[i].config(text=" ")  # Keep empty tile blank
        else:
            board_labels[i].config(text=str(val))

root = tk.Tk()
root.title("8-Puzzle Solver")
root.configure(bg="#f0f0f0")

frame_top = tk.Frame(root, bg="#f0f0f0")
frame_top.pack(pady=10)

tk.Label(frame_top, text="Enter Initial State (Leave one empty)", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, columnspan=3)
initial_entries = [tk.Entry(frame_top, width=3, font=("Arial", 14)) for _ in range(9)]
for i, entry in enumerate(initial_entries):
    entry.grid(row=1 + i // 3, column=i % 3, padx=5, pady=5)

tk.Label(frame_top, text="Enter Goal State (Leave one empty)", font=("Arial", 12), bg="#f0f0f0").grid(row=4, column=0, columnspan=3)
goal_entries = [tk.Entry(frame_top, width=3, font=("Arial", 14)) for _ in range(9)]
for i, entry in enumerate(goal_entries):
    entry.grid(row=5 + i // 3, column=i % 3, padx=5, pady=5)

tk.Button(root, text="Solve Now", font=("Arial", 14), command=solve_puzzle, bg="#4CAF50", fg="white").pack(pady=10)

frame_board = tk.Frame(root, bg="#f0f0f0")
frame_board.pack()

board_labels = [tk.Label(frame_board, text="", width=4, height=2, font=("Arial", 18), relief="ridge", bg="white") for _ in range(9)]
for i, label in enumerate(board_labels):
    label.grid(row=i // 3, column=i % 3, padx=5, pady=5)

root.mainloop()


