import tkinter as tk
from tkinter import messagebox

def calculate_discount():
    try:
        original = float(entry_original.get())
        discount = float(entry_discount.get())

        final_price = original - (original * discount / 100)

        label_result.config(text=f"Final Price: Rp. {final_price:,.2f}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers!")

# Main Window
root = tk.Tk()
root.title("Discount Calculator")
root.geometry("400x300")

# Original Price
label_original = tk.Label(root, text="Original Price:")
label_original.pack(pady=(20, 5))

entry_original = tk.Entry(root, width=20)
entry_original.pack()

# Discount
label_discount = tk.Label(root, text="Discount (%):")
label_discount.pack(pady=(15, 5))

entry_discount = tk.Entry(root, width=20)
entry_discount.pack()

# Calculate Button
btn = tk.Button(root, text="Calculate", command=calculate_discount)
btn.pack(pady=20)

# Result
label_result = tk.Label(root, text="Final Price: Rp. 0.00", font=("Arial", 12))
label_result.pack()

# Run App
root.mainloop()
