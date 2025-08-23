import tkinter as tk

# Function to update expression
def press(key):
    entry_text.set(entry_text.get() + str(key))

# Function to evaluate result
def equalpress():
    try:
        result = str(eval(entry_text.get()))
        entry_text.set(result)
    except:
        entry_text.set("Error")

# Function to clear input
def clear():
    entry_text.set("")

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("350x500")
root.configure(bg="#2e2e2e")  # Dark background

# Entry widget for input/output
entry_text = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_text, font=('Arial', 20), bg="#d1d1d1", bd=10, relief="sunken", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15, pady=20)

# Button layout
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

# Create buttons dynamically
for (text, row, col) in buttons:
    if text == "=":
        b = tk.Button(root, text=text, font=('Arial', 18, 'bold'), bg="#4CAF50", fg="white",
                      command=equalpress, height=2, width=6)
    else:
        b = tk.Button(root, text=text, font=('Arial', 18, 'bold'), bg="#333", fg="white",
                      command=lambda t=text: press(t), height=2, width=6)
    b.grid(row=row, column=col, padx=5, pady=5)

# Clear button
clear_btn = tk.Button(root, text="C", font=('Arial', 18, 'bold'), bg="red", fg="white",
                      command=clear, height=2, width=28)
clear_btn.grid(row=5, column=0, columnspan=4, padx=5, pady=5)

# Run the application
root.mainloop()
