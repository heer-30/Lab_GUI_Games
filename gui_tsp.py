import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.animation import FuncAnimation
import networkx as nx
import itertools

animation_reference = None  # to avoid garbage collection

def dfs(graph, start):
    stack = [(start, [start])]
    min_path, min_cost = None, float('inf')
    iterations = 0

    while stack:
        (vertex, path) = stack.pop()
        iterations += 1
        for next_vertex in set(range(len(graph))) - set(path):
            new_path = path + [next_vertex]
            if len(new_path) == len(graph):
                cost = sum(graph[new_path[i]][new_path[i + 1]] for i in range(len(new_path) - 1))
                cost += graph[new_path[-1]][start]
                if cost < min_cost:
                    min_cost = cost
                    min_path = new_path
            else:
                stack.append((next_vertex, new_path))

    return min_path, min_cost, iterations

def bfs(graph, start):
    queue = [(start, [start])]
    min_path, min_cost = None, float('inf')
    iterations = 0

    while queue:
        (vertex, path) = queue.pop(0)
        iterations += 1
        for next_vertex in set(range(len(graph))) - set(path):
            new_path = path + [next_vertex]
            if len(new_path) == len(graph):
                cost = sum(graph[new_path[i]][new_path[i + 1]] for i in range(len(new_path) - 1))
                cost += graph[new_path[-1]][start]
                if cost < min_cost:
                    min_cost = cost
                    min_path = new_path
            else:
                queue.append((next_vertex, new_path))

    return min_path, min_cost, iterations

def draw_graph(graph_matrix, best_path):
    global animation_reference
    G = nx.Graph()
    n = len(graph_matrix)

    for i in range(n):
        G.add_node(i)
        for j in range(i + 1, n):
            G.add_edge(i, j, weight=graph_matrix[i][j])

    pos = nx.circular_layout(G)
    edge_labels = nx.get_edge_attributes(G, 'weight')

    fig, ax = plt.subplots(figsize=(7, 5))
    plt.subplots_adjust(left=0.1, right=0.9, top=0.9, bottom=0.1)

    nx.draw(G, pos, with_labels=True, ax=ax, node_color='#87CEEB', node_size=700, font_weight='bold')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax, font_size=10,
                                 bbox=dict(facecolor='white', edgecolor='none', boxstyle='round,pad=0.3'))

    if best_path:
        path_edges = [(best_path[i], best_path[i + 1]) for i in range(len(best_path) - 1)]
        path_edges.append((best_path[-1], best_path[0]))
        animated_edges = []

        def update(frame):
            if frame < len(path_edges):
                animated_edges.append(path_edges[frame])
                ax.clear()
                nx.draw(G, pos, with_labels=True, ax=ax, node_color='#87CEEB', node_size=700, font_weight='bold')
                nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax, font_size=10,
                                             bbox=dict(facecolor='white', edgecolor='none', boxstyle='round,pad=0.3'))
                nx.draw_networkx_edges(G, pos, edgelist=animated_edges, edge_color='red', width=3, ax=ax)

        animation_reference = FuncAnimation(fig, update, frames=len(path_edges), interval=1000, repeat=False)

    return fig

def solve():
    try:
        n = int(entry_cities.get())
        lines = text_matrix.get("1.0", tk.END).strip().split('\n')
        matrix = [list(map(int, line.strip().split())) for line in lines]
        if len(matrix) != n or any(len(row) != n for row in matrix):
            raise ValueError("Matrix dimensions must match number of cities.")

        algo = algo_var.get()
        if algo == "DFS":
            best_path, cost, iterations = dfs(matrix, 0)
        elif algo == "BFS":
            best_path, cost, iterations = bfs(matrix, 0)
        else:
            raise ValueError("Unsupported algorithm selected.")

        result_text.set(f"Best Path: {best_path}\nCost: {cost}\nIterations: {iterations}")
        fig = draw_graph(matrix, best_path)
        display_graph(fig)

    except Exception as e:
        messagebox.showerror("Error", f"Invalid input:\n{e}")

def reset():
    entry_cities.delete(0, tk.END)
    text_matrix.delete("1.0", tk.END)
    result_text.set("")
    for widget in graph_frame.winfo_children():
        widget.destroy()

def display_graph(fig):
    for widget in graph_frame.winfo_children():
        widget.destroy()
    canvas = FigureCanvasTkAgg(fig, master=graph_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

# GUI setup
root = tk.Tk()
root.title("Travelling Salesman Problem")

# Fonts
title_font = ("Arial", 20, "bold")
label_font = ("Arial", 12)
button_font = ("Arial", 12, "bold")

# Title
tk.Label(root, text="Travelling Salesman Problem", font=title_font).pack(pady=10)

# Input Frame
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Number of Cities:", font=label_font).grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_cities = tk.Entry(input_frame, font=label_font, width=5)
entry_cities.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Adjacency Matrix:", font=label_font).grid(row=1, column=0, sticky="nw", padx=5, pady=5)
text_matrix = tk.Text(input_frame, height=6, width=30, font=("Courier", 12))
text_matrix.grid(row=1, column=1, padx=5, pady=5)

tk.Label(input_frame, text="Algorithm:", font=label_font).grid(row=2, column=0, sticky="w", padx=5, pady=5)
algo_var = tk.StringVar(value="DFS")
algo_menu = ttk.Combobox(input_frame, textvariable=algo_var, values=["DFS", "BFS"], state="readonly", font=label_font, width=10)
algo_menu.grid(row=2, column=1, padx=5, pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=5)

tk.Button(button_frame, text="Solve", font=button_font, bg="green", fg="white", command=solve).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Reset", font=button_font, bg="red", fg="white", command=reset).grid(row=0, column=1, padx=10)

# Result
tk.Label(root, text="Result:", font=label_font).pack(pady=(10, 0))
result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, font=("Courier", 12), bg="#f0f0f0", justify="left", anchor="w", relief="solid", width=40)
result_label.pack(pady=5)

# Graph Frame
graph_frame = tk.Frame(root, relief="ridge", borderwidth=2)
graph_frame.pack(pady=10, fill='both', expand=True)

# Start the GUI
root.mainloop()

