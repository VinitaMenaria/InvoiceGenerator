import tkinter as tk
from invoice import save_invoice

root = tk.Tk()
root.title("Invoice Generator")

tk.Label(root, text="Client Name").pack()
client_entry = tk.Entry(root)
client_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

def submit():
    save_invoice(client_entry.get(), amount_entry.get())

tk.Button(root, text="Generate Invoice", command=submit).pack()

root.mainloop()
