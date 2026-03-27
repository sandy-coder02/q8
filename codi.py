import tkinter as tk

def convert_length():
    try:
        meters = float(entry.get())
        km = meters / 1000
        result_label.config(text=f"{km} km")
    except:
        result_label.config(text="Enter valid number")

# Create window
root = tk.Tk()
root.title("Length Converter")
root.geometry("300x200")

# Title
title_label = tk.Label(root, text="Length Converter", font=("Arial", 16))
title_label.pack(pady=10)

# Input label
label = tk.Label(root, text="Enter length in meters:")
label.pack()

# Entry box
entry = tk.Entry(root)
entry.pack(pady=5)

# Convert button
convert_button = tk.Button(root, text="Convert to KM", command=convert_length)
convert_button.pack(pady=10)

# Result
result_label = tk.Label(root, text="")
result_label.pack()

# Run app
root.mainloop()