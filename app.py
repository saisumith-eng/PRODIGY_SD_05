import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import ttk
import csv

def scrape_products():
    query = entry.get()
    if not query:
        messagebox.showerror("Error", "Please enter a product name")
        return

    url = f"https://www.flipkart.com/search?q={query}"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        messagebox.showerror("Error", "Failed to retrieve data")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    products, prices, ratings = [], [], []

    # Flipkart selectors (these may change depending on website structure)
    for item in soup.select("div._4rR01T"):  # product title
        products.append(item.get_text())

    for item in soup.select("div._30jeq3"):  # price
        prices.append(item.get_text())

    for item in soup.select("div._3LWZlK"):  # ratings
        ratings.append(item.get_text())

    data = list(zip(products, prices, ratings))

    # Save to CSV
    file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                             filetypes=[("CSV files", "*.csv")])
    if file_path:
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Product", "Price", "Rating"])
            writer.writerows(data)
        messagebox.showinfo("Success", f"Data saved to {file_path}")

    # Display in Treeview
    for row in tree.get_children():
        tree.delete(row)
    for product, price, rating in data:
        tree.insert("", "end", values=(product, price, rating))

# Tkinter UI
root = tk.Tk()
root.title("Web Scraping App - E-commerce Products")
root.geometry("800x500")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Enter Product:").grid(row=0, column=0, padx=5)
entry = tk.Entry(frame, width=40)
entry.grid(row=0, column=1, padx=5)

btn = tk.Button(frame, text="Scrape", command=scrape_products)
btn.grid(row=0, column=2, padx=5)

# Treeview for results
columns = ("Product", "Price", "Rating")
tree = ttk.Treeview(root, columns=columns, show="headings", height=15)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=250)

tree.pack(pady=10)

root.mainloop()
