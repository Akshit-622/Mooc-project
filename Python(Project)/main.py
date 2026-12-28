# Simple Inventory Management System (Tkinter + CSV + Matplotlib)
# Run: python main.py

import csv
import os
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

CSV_FILE = "inventory.csv"
items = []          # List to hold all inventory rows
selected_id = None  # ID of the currently clicked row


# --- 1. Load & Save CSV ---

def load_data():
    items.clear()
    if not os.path.exists(CSV_FILE):
        save_data()
        return

    with open(CSV_FILE, "r", newline="") as f:
        reader = csv.reader(f)
        next(reader, None)  # Skip header row
        for row in reader:
            if row:
                items.append([int(row[0]), row[1], row[2], int(row[3]), float(row[4])])


def save_data():
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Category", "Quantity", "Price"])
        writer.writerows(items)


# --- 2. Table & Form Helpers ---

def show_table(data=None):
    # Clear old rows
    for row in table.get_children():
        table.delete(row)

    if data is None:
        data = items

    # Insert each item into the table
    for item in data:
        total = item[3] * item[4]
        table.insert("", tk.END, values=(item[0], item[1], item[2], item[3], item[4], total))


def clear_form():
    global selected_id
    selected_id = None
    name_box.delete(0, tk.END)
    cat_box.delete(0, tk.END)
    qty_box.delete(0, tk.END)
    price_box.delete(0, tk.END)


def get_inputs():
    name = name_box.get().strip()
    cat = cat_box.get().strip()
    qty = qty_box.get().strip()
    price = price_box.get().strip()

    if name == "" or cat == "" or qty == "" or price == "":
        messagebox.showwarning("Error", "Please fill all fields!")
        return None

    try:
        return name, cat, int(qty), float(price)
    except ValueError:
        messagebox.showerror("Error", "Quantity and Price must be numbers!")
        return None


# --- 3. Button Functions ---

def add_item():
    data = get_inputs()
    if data is None:
        return

    name, cat, qty, price = data
    # else last item for -1 then 0 for its first param i.e id
    new_id = 1 if len(items) == 0 else items[-1][0] + 1

    items.append([new_id, name, cat, qty, price])
    save_data()
    show_table()
    clear_form()
    messagebox.showinfo("Done", "Item added!")


def update_item():
    if selected_id is None:
        messagebox.showwarning("Select Item", "Click an item in the table first!")
        return

    data = get_inputs()
    if data is None:
        return

    name, cat, qty, price = data
    for item in items:
        if item[0] == selected_id:
            item[1] = name
            item[2] = cat
            item[3] = qty
            item[4] = price
            break

    save_data()
    show_table()
    clear_form()
    messagebox.showinfo("Done", "Item updated!")


def delete_item():
    if selected_id is None:
        messagebox.showwarning("Select Item", "Click an item in the table first!")
        return

    for item in items:
        if item[0] == selected_id:
            items.remove(item)
            break

    save_data()
    show_table()
    clear_form()
    messagebox.showinfo("Done", "Item deleted!")


def search_item():
    word = search_box.get().strip().lower()
    result = []
    for item in items:
        if word in item[1].lower() or word in item[2].lower():
            result.append(item)
    show_table(result)


def show_all():
    search_box.delete(0, tk.END)
    show_table()


def show_chart():
    if len(items) == 0:
        messagebox.showwarning("Empty", "No items to plot!")
        return

    names = []
    quantities = []
    for item in items:
        names.append(item[1])
        quantities.append(item[3])

    plt.figure(figsize=(8, 4))
    plt.bar(names, quantities, color="steelblue")
    plt.title("Inventory Stock Quantity")
    plt.xlabel("Item Name")
    plt.ylabel("Quantity")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.show()


def select_row(event):
    global selected_id
    row = table.focus()
    if not row:
        return

    values = table.item(row, "values")
    selected_id = int(values[0])

    name_box.delete(0, tk.END)
    name_box.insert(0, values[1])
    cat_box.delete(0, tk.END)
    cat_box.insert(0, values[2])
    qty_box.delete(0, tk.END)
    qty_box.insert(0, values[3])
    price_box.delete(0, tk.END)
    price_box.insert(0, values[4])


# --- 4. GUI Window ---
# root is variable used to refer to tkinter window
root = tk.Tk()
root.title("Inventory Management System")
root.geometry("850x480")

# Title
tk.Label(root, text="Inventory Management System", font=("Arial", 16, "bold"), bg="navy", fg="white", pady=8).pack(fill=tk.X)

# Left Frame (Form)
left = tk.Frame(root, padx=15, pady=15)
left.pack(side=tk.LEFT, fill=tk.Y)

tk.Label(left, text="Item Name:").pack(anchor="w")
name_box = tk.Entry(left, width=22)
name_box.pack(pady=4)

tk.Label(left, text="Category:").pack(anchor="w")
cat_box = tk.Entry(left, width=22)
cat_box.pack(pady=4)

tk.Label(left, text="Quantity:").pack(anchor="w")
qty_box = tk.Entry(left, width=22)
qty_box.pack(pady=4)

tk.Label(left, text="Price (Rs.):").pack(anchor="w")
price_box = tk.Entry(left, width=22)
price_box.pack(pady=4)

tk.Button(left, text="Add Item", width=18, bg="green", fg="white", command=add_item).pack(pady=4)
tk.Button(left, text="Update Item", width=18, bg="blue", fg="white", command=update_item).pack(pady=4)
tk.Button(left, text="Delete Item", width=18, bg="red", fg="white", command=delete_item).pack(pady=4)
tk.Button(left, text="Clear", width=18, bg="gray", fg="white", command=clear_form).pack(pady=4)
tk.Button(left, text="View Chart", width=18, bg="orange", fg="white", command=show_chart).pack(pady=8)

# Right Frame (Search + Table)
right = tk.Frame(root, padx=10, pady=15)
right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

# Search Bar
top = tk.Frame(right)
top.pack(fill=tk.X, pady=5)
tk.Label(top, text="Search:").pack(side=tk.LEFT)
search_box = tk.Entry(top, width=25)
search_box.pack(side=tk.LEFT, padx=5)
tk.Button(top, text="Search", command=search_item).pack(side=tk.LEFT, padx=3)
tk.Button(top, text="Show All", command=show_all).pack(side=tk.LEFT, padx=3)

# Table
cols = ("ID", "Name", "Category", "Qty", "Price", "Total")
table = ttk.Treeview(right, columns=cols, show="headings")
for col in cols:
    table.heading(col, text=col)
    table.column(col, width=90, anchor="center")

table.pack(fill=tk.BOTH, expand=True)
table.bind("<<TreeviewSelect>>", select_row)

# Start App
load_data()
show_table()
root.mainloop()