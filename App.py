import tkinter as tk
import random
import string

def generate_password():
    length = int(length_spinbox.get())
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    root.update()

# Main Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x250")
root.resizable(False, False)

# Title Label
title_label = tk.Label(root, text="Password Generator", font=("Arial", 16))
title_label.pack(pady=10)

# Password Entry
password_entry = tk.Entry(root, font=("Arial", 14), justify="center")
password_entry.pack(pady=10, padx=20, fill="x")

# Length Selection
length_label = tk.Label(root, text="Select Length:")
length_label.pack()

length_spinbox = tk.Spinbox(root, from_=6, to=32, width=5)
length_spinbox.pack(pady=5)

# Buttons
generate_btn = tk.Button(root, text="Generate", command=generate_password)
generate_btn.pack(pady=5)

copy_btn = tk.Button(root, text="Copy", command=copy_password)
copy_btn.pack(pady=5)

root.mainloop()
