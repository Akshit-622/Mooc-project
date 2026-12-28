# Simple Inventory Management System (Tkinter + CSV + Matplotlib)

An easy, beginner-friendly college project written in a single Python file (`main.py`) with no database. All items are stored in `inventory.csv`.

## Files Included
- `main.py` — Simple, easy-to-read Python code for the GUI, CSV storage, and chart.
- `inventory.csv` — 6 sample items ready for demo (opens in Excel).
- `requirements.txt` — Lists `matplotlib`.
- `README.md` — Setup and viva guide.

## How to Run
1. Extract the zip file and open a terminal inside the `inventory_management_system` folder.
2. Install `matplotlib`:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the program:
   ```bash
   python main.py
   ```
   *(On Mac/Linux, use `python3 main.py`.)*

## Easy Viva Explanation
- **Storage (`load_data` & `save_data`)**: Uses Python's `csv` module to read/write a simple list of items (`[ID, Name, Category, Quantity, Price]`) in `inventory.csv`.
- **GUI (`tkinter`)**: Uses `Entry` boxes for input, `Button` widgets for Add/Update/Delete/Search, and `ttk.Treeview` to show the table.
- **Chart (`show_chart`)**: Uses `matplotlib.pyplot.bar()` to plot each item's stock quantity as a bar chart.
