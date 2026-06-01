import tkinter as tk
from tkinter import messagebox

def water_jug_hill_climbing(capacity_x, capacity_y, target):
    state = (0, 0)
    visited = set()
    path = [state]

    while state[0] != target and state[1] != target:
        visited.add(state)
        x, y = state

        moves = [
            (capacity_x, y),
            (x, capacity_y),
            (0, y),
            (x, 0),
            (max(0, x - (capacity_y - y)), min(capacity_y, y + x)),
            (min(capacity_x, x + y), max(0, y - (capacity_x - x)))
        ]

        moves = sorted(moves, key=lambda s: abs(target - s[0]) + abs(target - s[1]))

        for new_state in moves:
            if new_state not in visited:
                state = new_state
                path.append(state)
                break
        else:
            messagebox.showerror("Error", "No solution found.")
            return []

    return path

def draw_jugs(x_amt, y_amt):
    steps = 20
    delay = 20

    current_x = getattr(draw_jugs, 'last_x', 0)
    current_y = getattr(draw_jugs, 'last_y', 0)

    draw_jugs.last_x = x_amt
    draw_jugs.last_y = y_amt

    def interpolate(v1, v2, step, total):
        return v1 + (v2 - v1) * step / total

    for step in range(1, steps + 1):
        canvas.delete("water")

        nx = interpolate(current_x, x_amt, step, steps)
        ny = interpolate(current_y, y_amt, step, steps)

        wh_x = int((nx / capacity_x) * 150) if capacity_x else 0
        wh_y = int((ny / capacity_y) * 150) if capacity_y else 0

        canvas.create_rectangle(50, 200 - wh_x, 100, 200, fill="#00aaff", width=0, tags="water")
        canvas.create_rectangle(200, 200 - wh_y, 250, 200, fill="#00aaff", width=0, tags="water")

        root.update()
        canvas.after(delay)

def solve():
    try:
        global capacity_x, capacity_y
        capacity_x = int(entry_x.get())
        capacity_y = int(entry_y.get())
        target = int(entry_target.get())

        canvas.delete("all")
        draw_jug_shapes()
        path_box.config(state='normal')
        path_box.delete('1.0', tk.END)

        path = water_jug_hill_climbing(capacity_x, capacity_y, target)
        path_box.insert(tk.END, "Solution Path:\n\n")
        for step in path:
            draw_jugs(step[0], step[1])
            path_box.insert(tk.END, f"{step}\n")

        path_box.config(state='disabled')

        if path:
            last = path[-1]
            if last[0] == target:
                messagebox.showinfo("🎯 Success", f"Target of {target}L achieved in Jug X!")
            else:
                messagebox.showinfo("🎯 Success", f"Target of {target}L achieved in Jug Y!")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid integers.")

def draw_jug_shapes():
    canvas.create_rectangle(50, 50, 100, 200, outline="#444", width=3, fill="#f4f4f4")  # Jug X
    canvas.create_rectangle(200, 50, 250, 200, outline="#444", width=3, fill="#f4f4f4")  # Jug Y
    canvas.create_text(75, 210, text="Jug X", font=("Helvetica", 11, "bold"))
    canvas.create_text(225, 210, text="Jug Y", font=("Helvetica", 11, "bold"))

def reset():
    canvas.delete("all")
    draw_jugs.last_x = 0
    draw_jugs.last_y = 0
    path_box.config(state='normal')
    path_box.delete('1.0', tk.END)
    path_box.config(state='disabled')
    entry_x.delete(0, tk.END)
    entry_y.delete(0, tk.END)
    entry_target.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title(" Water Jug Problem - Hill Climbing")
root.configure(bg="#f3f7fa")

style_font = ("Helvetica", 11)

heading = tk.Label(root, text=" Water Jug Problem", font=("Helvetica", 18, "bold"), bg="#f3f7fa", fg="#003366", pady=10)
heading.pack()

input_frame = tk.Frame(root, bg="#f3f7fa", pady=10)
input_frame.pack()

tk.Label(input_frame, text="Capacity of Jug X:", bg="#f3f7fa", font=style_font).grid(row=0, column=0, sticky="e")
entry_x = tk.Entry(input_frame, font=style_font, width=10)
entry_x.grid(row=0, column=1)

tk.Label(input_frame, text="Capacity of Jug Y:", bg="#f3f7fa", font=style_font).grid(row=1, column=0, sticky="e")
entry_y = tk.Entry(input_frame, font=style_font, width=10)
entry_y.grid(row=1, column=1)

tk.Label(input_frame, text="Target Amount:", bg="#f3f7fa", font=style_font).grid(row=2, column=0, sticky="e")
entry_target = tk.Entry(input_frame, font=style_font, width=10)
entry_target.grid(row=2, column=1)

btn_frame = tk.Frame(root, bg="#f3f7fa")
btn_frame.pack(pady=5)

solve_button = tk.Button(btn_frame, text="🔍 Solve", command=solve, bg="#007acc", fg="white", font=style_font, padx=12, pady=5)
solve_button.grid(row=0, column=0, padx=5)

reset_button = tk.Button(btn_frame, text="🔁 Reset", command=reset, bg="#999", fg="white", font=style_font, padx=12, pady=5)
reset_button.grid(row=0, column=1, padx=5)

canvas = tk.Canvas(root, width=300, height=250, bg="#ffffff", highlightthickness=0)
canvas.pack(pady=10)

path_box = tk.Text(root, height=10, width=30, font=("Courier New", 10), bg="#ffffff", bd=2, relief="ridge", state="disabled")
path_box.pack(pady=(0, 20))

draw_jugs.last_x = 0
draw_jugs.last_y = 0

root.mainloop()



