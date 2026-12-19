import tkinter as tk
from tkinter import messagebox

class RoutineCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("After-School Routine Checker")
        self.root.geometry("440x330")

        self.tasks = []
        self.current_index = 0

        # Task input
        tk.Label(root, text="Enter a task:", font=("Arial", 11)).pack(pady=(12, 4))
        self.task_entry = tk.Entry(root, width=38, font=("Arial", 11))
        self.task_entry.pack()
        self.task_entry.bind("<Return>", lambda event: self.add_task())

        # Action buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=8)

        tk.Button(btn_frame, text="Add Task", command=self.add_task, width=12).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Next Task", command=self.show_next_task, width=12).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Clear All", command=self.clear_tasks, width=12).grid(row=0, column=2, padx=5)

        # Warning / status label
        self.status_label = tk.Label(root, text="", fg="#b45309", font=("Arial", 10, "bold"))
        self.status_label.pack(pady=4)

        # Routine area (responds to mouse clicks)
        tk.Label(root, text="Routine Area (click a task):", font=("Arial", 10)).pack(pady=(6, 2))
        self.routine_listbox = tk.Listbox(root, width=48, height=7, font=("Arial", 10))
        self.routine_listbox.pack(padx=12)
        self.routine_listbox.bind("<Button-1>", self.on_routine_click)

        # Next task banner
        self.next_label = tk.Label(
            root,
            text="Next task: (none yet)",
            font=("Arial", 11, "bold"),
            fg="#1d4ed8",
        )
        self.next_label.pack(pady=10)

    def add_task(self):
        task = self.task_entry.get().strip()
        if not task:
            self.status_label.config(text="Warning: Please enter a task before adding.")
            messagebox.showwarning("Empty Task", "No task was entered.")
            return

        self.tasks.append(task)
        self.routine_listbox.insert(tk.END, f"{len(self.tasks)}. {task}")
        self.task_entry.delete(0, tk.END)
        self.status_label.config(text=f"Added: {task}")

        if len(self.tasks) == 1:
            self.next_label.config(text=f"Next task: {self.tasks[0]}")

    def on_routine_click(self, event):
        index = self.routine_listbox.nearest(event.y)
        if 0 <= index < len(self.tasks):
            self.current_index = index
            selected = self.tasks[index]
            self.status_label.config(
                text=f"Clicked routine item #{index + 1} ('{selected}') at ({event.x}, {event.y})"
            )

    def show_next_task(self):
        if not self.tasks:
            self.status_label.config(text="Warning: Your routine is empty.")
            messagebox.showwarning("No Tasks", "Add at least one task first.")
            return

        task = self.tasks[self.current_index]
        self.next_label.config(text=f"Next task: {task}")
        self.status_label.config(text=f"Showing task {self.current_index + 1} of {len(self.tasks)}")

        # Highlight the current task in the list
        self.routine_listbox.selection_clear(0, tk.END)
        self.routine_listbox.selection_set(self.current_index)
        self.routine_listbox.activate(self.current_index)

        # Advance (wraps around to 0 at the end)
        self.current_index = (self.current_index + 1) % len(self.tasks)

    def clear_tasks(self):
        self.tasks.clear()
        self.current_index = 0
        self.routine_listbox.delete(0, tk.END)
        self.next_label.config(text="Next task: (none yet)")
        self.status_label.config(text="Routine cleared.")

if __name__ == "__main__":
    root = tk.Tk()
    app = RoutineCheckerApp(root)
    root.mainloop()