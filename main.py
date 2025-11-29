# ------------------------------ MAIN INTERFACE FILE ------------------------------
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# Import Create Account Window Function
from create_account import open_create_window


# Database Connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="depoist"
    )


# Deposit Amount
def deposit_amount():
    acc = acc_entry.get()
    ifsc = ifsc_entry.get()
    phone = phone_entry.get()
    amt = amount_entry.get()

    if not acc or not ifsc or not phone or not amt:
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT balance FROM customers WHERE account_no=%s AND ifsc=%s AND phone=%s",
            (acc, ifsc, phone)
        )
        result = cursor.fetchone()

        if result:
            new_balance = result[0] + float(amt)

            cursor.execute(
                "UPDATE customers SET balance=%s WHERE account_no=%s",
                (new_balance, acc)
            )

            cursor.execute(
                "INSERT INTO deposits (account_no, deposit_amount) VALUES (%s, %s)",
                (acc, amt)
            )

            conn.commit()

            messagebox.showinfo("Success", f"Deposit Successful!\nNew Balance: {new_balance}")

            # CLEAR AFTER DEPOSIT
            acc_entry.delete(0, tk.END)
            ifsc_entry.delete(0, tk.END)
            phone_entry.delete(0, tk.END)
            amount_entry.delete(0, tk.END)

        else:
            messagebox.showerror("Error", "Customer details do not match!")

    except mysql.connector.Error as err:
        messagebox.showerror("Error", str(err))


# Search Customer (ALL details)
def search_customer():
    value = search_entry.get()
    for row in tree.get_children():
        tree.delete(row)

    try:
        conn = connect_db()
        cursor = conn.cursor()

        sql = """
            SELECT account_no, name, phone, email, age, city, address, occupation, gender,
                   pancard, security_question, dob, guardian_name, ifsc, balance
            FROM customers
            WHERE account_no=%s OR name=%s
        """

        cursor.execute(sql, (value, value))
        rows = cursor.fetchall()

        for row in rows:
            tree.insert("", tk.END, values=row)

    except mysql.connector.Error as err:
        messagebox.showerror("Error", str(err))


# ------------------------------ GUI START ------------------------------
root = tk.Tk()
root.title("Banking System")
root.geometry("1500x700")


# Top Buttons
top_frame = tk.Frame(root)
top_frame.pack(pady=10)

tk.Button(
    top_frame,
    text="CREATE",
    command=lambda: open_create_window(root),
    width=20,
    bg="#4287f5",
    fg="white"
).grid(row=0, column=0, padx=10)

tk.Button(top_frame, text="DEPOSIT", width=20, bg="#42f54e").grid(row=0, column=1, padx=10)


# Deposit Fields
form_frame = tk.Frame(root)
form_frame.pack(pady=10)

tk.Label(form_frame, text="Account Number:", font=("Arial", 12)).grid(row=0, column=0, pady=5)
acc_entry = tk.Entry(form_frame, font=("Arial", 12))
acc_entry.grid(row=0, column=1)

tk.Label(form_frame, text="IFSC Code:", font=("Arial", 12)).grid(row=1, column=0, pady=5)
ifsc_entry = tk.Entry(form_frame, font=("Arial", 12))
ifsc_entry.grid(row=1, column=1)

tk.Label(form_frame, text="Phone Number:", font=("Arial", 12)).grid(row=2, column=0, pady=5)
phone_entry = tk.Entry(form_frame, font=("Arial", 12))
phone_entry.grid(row=2, column=1)

tk.Label(form_frame, text="Deposit Amount:", font=("Arial", 12)).grid(row=3, column=0, pady=5)
amount_entry = tk.Entry(form_frame, font=("Arial", 12))
amount_entry.grid(row=3, column=1)


# Deposit Button
tk.Button(
    root,
    text="DEPOSIT",
    command=deposit_amount,
    width=20,
    bg="green",
    fg="white"
).pack(pady=15)


# Search Section
search_frame = tk.Frame(root)
search_frame.pack(pady=10)

tk.Label(search_frame, text="Search (Name / Account No):", font=("Arial", 12)).grid(row=0, column=0, padx=5)
search_entry = tk.Entry(search_frame, font=("Arial", 12))
search_entry.grid(row=0, column=1, padx=5)

tk.Button(
    search_frame,
    text="SEARCH",
    command=search_customer,
    bg="blue",
    fg="white"
).grid(row=0, column=2, padx=5)


# -------------------- FULL TABLE DISPLAY --------------------
columns = (
    "acc", "name", "phone", "email", "age", "city", "address", "occupation",
    "gender", "pancard", "security_question", "dob", "guardian_name",
    "ifsc", "balance"
)

tree = ttk.Treeview(root, columns=columns, show="headings", height=12)
tree.pack(fill="x", padx=20, pady=20)

headings = [
    "Account No", "Name", "Phone", "Email", "Age", "City", "Address", "Occupation",
    "Gender", "Pancard", "Security Q", "DOB", "Guardian",
    "IFSC", "Balance"
]

for col, title in zip(columns, headings):
    tree.heading(col, text=title)
    tree.column(col, width=150)

root.mainloop()
