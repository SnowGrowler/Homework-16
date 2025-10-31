import tkinter as tk
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())
        chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(chars) for _ in range(length))
        result_var.set(password)
    except ValueError:
        result_var.set("Enter a valid number")

root = tk.Tk()
root.title("Password Generator")

tk.Label(root, text="Password Length:").pack()
length_entry = tk.Entry(root)
length_entry.pack()

tk.Button(root, text="Generate", command=generate_password).pack()

result_var = tk.StringVar()
tk.Entry(root, textvariable=result_var, width=30).pack()

root.mainloop()