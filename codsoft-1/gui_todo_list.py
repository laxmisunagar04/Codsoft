import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # pip install pillow

# Create main window
root = tk.Tk()
root.title("To-Do List App")
root.geometry("500x600")
root.config(bg="#f0f4f7")  # light background

tasks = []

def update_listbox():
    listbox.delete(0, tk.END)
    for task in tasks:
        listbox.insert(tk.END, task)

def add_task():
    task = entry.get()
    if task != "":
        tasks.append(task)
        update_listbox()
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected_task_index = listbox.curselection()[0]
        tasks.pop(selected_task_index)
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Please select a task to delete!")

def update_task():
    try:
        selected_task_index = listbox.curselection()[0]
        new_task = entry.get()
        if new_task != "":
            tasks[selected_task_index] = new_task
            update_listbox()
            entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter the updated task!")
    except:
        messagebox.showwarning("Warning", "Please select a task to update!")

# ===== Header Section =====
title = tk.Label(root, text="📝 To-Do List", font=("Arial", 22, "bold"), bg="#f0f4f7", fg="#2c3e50")
title.pack(pady=10)

subtitle = tk.Label(root, text="Organize your tasks efficiently!", font=("Arial", 12), bg="#f0f4f7", fg="#34495e")
subtitle.pack(pady=5)

# ===== Image Section =====
try:
    image = Image.open("todo_icon.png")  # ← place an image in the same folder
    image = image.resize((80, 80))
    photo = ImageTk.PhotoImage(image)
    img_label = tk.Label(root, image=photo, bg="#f0f4f7")
    img_label.pack(pady=5)
except:
    pass  # if image not found, skip

# ===== Task List Section =====
main_frame = tk.Frame(root, bg="#f0f4f7")
main_frame.pack(pady=10)

listbox = tk.Listbox(main_frame, width=40, height=10, selectmode=tk.SINGLE, font=("Arial", 12))
listbox.pack(side=tk.LEFT, fill=tk.BOTH)

scrollbar = tk.Scrollbar(main_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.BOTH)

listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

# ===== Entry Section =====
entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=10)

# ===== Button Section =====
button_frame = tk.Frame(root, bg="#f0f4f7")
button_frame.pack(pady=10)

add_button = tk.Button(button_frame, text="Add Task", width=12, bg="#27ae60", fg="white", command=add_task)
add_button.grid(row=0, column=0, padx=5)

update_button = tk.Button(button_frame, text="Update Task", width=12, bg="#2980b9", fg="white", command=update_task)
update_button.grid(row=0, column=1, padx=5)

delete_button = tk.Button(button_frame, text="Delete Task", width=12, bg="#c0392b", fg="white", command=delete_task)
delete_button.grid(row=0, column=2, padx=5)

# ===== Footer =====
footer = tk.Label(root, text="✔ Stay productive, stay organized!", font=("Arial", 10, "italic"), bg="#f0f4f7", fg="#7f8c8d")
footer.pack(side="bottom", pady=10)

# Run the app
root.mainloop()

