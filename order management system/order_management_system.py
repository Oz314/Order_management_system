import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os
import numpy as np
import matplotlib.pyplot as plt

# ====== CSV FILE ======
CSV_FILE = "orders.csv"

# Check if the file exists, otherwise create it with headers
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Customer", "Product", "Amount"])


# ====== FUNCTIONS ======
def add_order():
    """Add an order to the table and the CSV file"""
    customer = entry_customer.get().strip()
    product = entry_product.get().strip()
    amount = entry_amount.get().strip()

    if not customer or not product or not amount:
        messagebox.showwarning("Warning", "Please fill in all fields.")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number.")
        return

    # Save to CSV file
    with open(CSV_FILE, mode="a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([customer, product, amount])

    # Add to Tkinter table
    table.insert("", tk.END, values=(customer, product, amount))

    # Clear input fields
    entry_customer.delete(0, tk.END)
    entry_product.delete(0, tk.END)
    entry_amount.delete(0, tk.END)

    calculate_total()


def load_orders():
    """Load orders from the CSV file"""
    table.delete(*table.get_children())
    if not os.path.exists(CSV_FILE):
        return
    with open(CSV_FILE, mode="r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            table.insert("", tk.END, values=(row["Customer"], row["Product"], row["Amount"]))

    calculate_total()


def calculate_total():
    """Calculate total sales using NumPy"""
    amounts = []
    for row in table.get_children():
        value = float(table.item(row)["values"][2])
        amounts.append(value)

    if amounts:
        total = np.sum(amounts)
        label_total.config(text=f"Total Sales: {total:.2f} FCFA")
    else:
        label_total.config(text="Total Sales: 0 FCFA")


def show_chart():
    """Display a bar chart of sales per customer"""
    customers = {}
    for row in table.get_children():
        customer = table.item(row)["values"][0]
        amount = float(table.item(row)["values"][2])
        customers[customer] = customers.get(customer, 0) + amount

    if not customers:
        messagebox.showinfo("Info", "No data to display.")
        return

    names = list(customers.keys())
    sales = list(customers.values())

    plt.figure(figsize=(6, 4))
    plt.bar(names, sales)
    plt.title("Sales by Customer")
    plt.xlabel("Customer")
    plt.ylabel("Total Amount (FCFA)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()


# ====== TKINTER INTERFACE ======
root = tk.Tk()
root.title("Customer Order Management")
root.geometry("650x500")
root.resizable(False, False)

# Input frame
frame_input = tk.LabelFrame(root, text="New Order", padx=10, pady=10)
frame_input.pack(fill="x", padx=10, pady=5)

tk.Label(frame_input, text="Customer:").grid(row=0, column=0, padx=5, pady=5)
entry_customer = tk.Entry(frame_input)
entry_customer.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Product:").grid(row=1, column=0, padx=5, pady=5)
entry_product = tk.Entry(frame_input)
entry_product.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Amount (FCFA):").grid(row=2, column=0, padx=5, pady=5)
entry_amount = tk.Entry(frame_input)
entry_amount.grid(row=2, column=1, padx=5, pady=5)

tk.Button(frame_input, text="Add Order", command=add_order, bg="#4CAF50", fg="white").grid(row=3, column=0, columnspan=2, pady=10)

# Table frame
frame_table = tk.LabelFrame(root, text="Order List", padx=10, pady=10)
frame_table.pack(fill="both", expand=True, padx=10, pady=5)

columns = ("Customer", "Product", "Amount")
table = ttk.Treeview(frame_table, columns=columns, show="headings", height=10)
for col in columns:
    table.heading(col, text=col)
    table.column(col, width=150)
table.pack(fill="both", expand=True)

# Bottom frame
frame_bottom = tk.Frame(root)
frame_bottom.pack(fill="x", padx=10, pady=10)

tk.Button(frame_bottom, text="Show Sales Chart", command=show_chart, bg="#2196F3", fg="white").pack(side="left", padx=10)
label_total = tk.Label(frame_bottom, text="Total Sales: 0 FCFA", font=("Arial", 11, "bold"))
label_total.pack(side="right")

# Load existing data at startup
load_orders()

root.mainloop()
