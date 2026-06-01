import tkinter as tk
from tkinter import messagebox


def find_s_algorithm(training_data):
    hypothesis = None
    steps = []

    for i, (example, label) in enumerate(training_data):
        if label:  # Only consider positive examples
            if hypothesis is None:
                hypothesis = example.copy()
                steps.append(f"Step {i + 1}:\nFirst positive example\n→ Hypothesis = {hypothesis}")
            else:
                for j in range(len(example)):
                    if hypothesis[j] != example[j]:
                        hypothesis[j] = '?'
                steps.append(f"Step {i + 1}:\nUpdated with {example}\n→ Hypothesis = {hypothesis}")
        else:
            steps.append(f"Step {i + 1}:\nNegative example ignored\n→ {example}")

    return hypothesis, steps


def run_find_s():
    try:
        input_text = data_text.get("1.0", tk.END).strip()
        lines = input_text.split("\n")
        training_data = []

        for line in lines:
            parts = line.strip().split(',')
            if len(parts) < 2:
                continue
            example = parts[:-1]
            label = parts[-1].strip().lower()
            if label not in ['true', 'false']:
                raise ValueError("Label must be 'True' or 'False'")
            training_data.append((example, label == 'true'))

        hypothesis, steps = find_s_algorithm(training_data)

        result_output.config(state="normal")
        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, "Final Hypothesis:\n" + str(hypothesis))
        result_output.config(state="disabled")

        step_output.config(state="normal")
        step_output.delete("1.0", tk.END)

        for line in steps:
            step_output.insert(tk.END, line + "\n\n")

        # Styling tags
        step_output.tag_configure("step", foreground="blue", font=("Courier", 10, "bold"))
        step_output.tag_configure("text", foreground="black", font=("Courier", 10))

        # Apply tags
        index = "1.0"
        for line in steps:
            step_line_count = line.count("\n") + 1
            step_output.tag_add("step", index, f"{index} lineend")
            next_index = step_output.index(f"{index} + {step_line_count} lines")
            step_output.tag_add("text", f"{index} + 1 line", next_index)
            index = step_output.index(f"{next_index} + 1 line")

        step_output.config(state="disabled")

    except Exception as e:
        messagebox.showerror("Error", f"Invalid input!\n{str(e)}")


def clear_fields():
    data_text.delete("1.0", tk.END)
    result_output.config(state="normal")
    result_output.delete("1.0", tk.END)
    result_output.config(state="disabled")
    step_output.config(state="normal")
    step_output.delete("1.0", tk.END)
    step_output.config(state="disabled")


# GUI Setup
root = tk.Tk()
root.title("Find-S Algorithm GUI")
root.geometry("900x750")
root.configure(bg="white")

tk.Label(root, text="Find-S Algorithm", font=("Helvetica", 20, "bold"), bg="white").pack(pady=15)

frame = tk.Frame(root, bg="white")
frame.pack(pady=10)

tk.Label(frame, text="Enter Training Data (Comma Separated):", font=("Arial", 12), bg="white").pack(anchor="w")

sample_note = tk.Label(
    frame,
    text="Format: attribute1,attribute2,…,attributeN,Label(True/False)",
    font=("Arial", 10, "italic"),
    fg="gray",
    bg="white"
)
sample_note.pack(anchor="w")

data_text = tk.Text(frame, height=10, width=100, font=("Courier", 10), bg="#f4f4f4", wrap="word")
data_text.pack(pady=5)

btn_frame = tk.Frame(root, bg="white")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Run Find-S", command=run_find_s, bg="#4CAF50", fg="white", font=("Arial", 12), width=15).pack(side="left", padx=10)
tk.Button(btn_frame, text="Clear", command=clear_fields, bg="#f44336", fg="white", font=("Arial", 12), width=10).pack(side="left", padx=10)

output_frame = tk.Frame(root, bg="white")
output_frame.pack(pady=20)

# Final Hypothesis Output
tk.Label(output_frame, text="Final Hypothesis Output:", font=("Arial", 14, "bold"), bg="white").pack(anchor="w")
result_output = tk.Text(output_frame, height=3, width=100, font=("Arial", 12), state="disabled", bg="#eef2f3", wrap="word")
result_output.pack()

# Step-by-Step Hypothesis Evolution
tk.Label(output_frame, text="Step-by-Step Hypothesis Evolution:", font=("Arial", 14, "bold"), bg="white").pack(anchor="w", pady=(20, 0))

step_output = tk.Text(
    output_frame,
    height=20,
    width=100,
    font=("Courier", 10),
    state="disabled",
    bg="#e3f2fd",
    wrap="word"
)
step_output.pack(pady=5)

root.mainloop()


