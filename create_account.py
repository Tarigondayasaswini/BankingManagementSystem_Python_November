# ------------------------ CREATE ACCOUNT WINDOW FILE ------------------------
import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector


# Database Connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="depoist"
    )


def open_create_window(root):
    create = tk.Toplevel(root)
    create.title("Create New Account")
    create.geometry("650x750")

    # ------------------- NORMAL ENTRY FIELDS -------------------
    fields = {
        "Account Number": "account_no",
        "Name": "name",
        "Phone": "phone",
        "Email": "email",
        "Age": "age",
        "City": "city",
        "Address": "address",
        "Occupation": "occupation",
        "Pancard": "pancard",
        "Date of Birth (YYYY-MM-DD)": "dob",
        "Guardian Name": "guardian_name",
        "IFSC Code": "ifsc",
        "Initial Amount": "initial_amount"     # only entry; NOT a DB column
    }

    entries = {}
    row = 0

    for label, field in fields.items():
        tk.Label(create, text=label + ":", font=("Arial", 12)).grid(
            row=row, column=0, padx=10, pady=5, sticky="w"
        )
        entry = tk.Entry(create, font=("Arial", 12))
        entry.grid(row=row, column=1, padx=10, pady=5)
        entries[field] = entry
        row += 1

    # ------------------- GENDER RADIO BUTTONS -------------------
    tk.Label(create, text="Gender:", font=("Arial", 12)).grid(row=row, column=0, padx=10, pady=5, sticky="w")

    gender_var = tk.StringVar()
    tk.Radiobutton(create, text="Male", variable=gender_var, value="Male").grid(row=row, column=1, sticky="w")
    tk.Radiobutton(create, text="Female", variable=gender_var, value="Female").grid(row=row, column=1, padx=80)
    row += 1

    # ------------------- SECURITY QUESTION DROPDOWN -------------------
    tk.Label(create, text="Security Question:", font=("Arial", 12)).grid(
        row=row, column=0, padx=10, pady=5, sticky="w"
    )

    sec_var = tk.StringVar()
    sec_combo = ttk.Combobox(create, textvariable=sec_var, state="readonly",
                             values=[
                                 "What is your favourite hobby?",
                                 "What is your first school name?",
                                 "What is your favourite teacher?"
                             ])
    sec_combo.grid(row=row, column=1, padx=10, pady=5)
    row += 1

    # ------------------- SECURITY ANSWER -------------------
    tk.Label(create, text="Security Answer:", font=("Arial", 12)).grid(
        row=row, column=0, padx=10, pady=5, sticky="w"
    )

    sec_answer = tk.Entry(create, font=("Arial", 12))
    sec_answer.grid(row=row, column=1, padx=10, pady=5)
    row += 1

    # ------------------- ADD CUSTOMER FUNCTION -------------------
    def add_customer():
        data = {field: entry.get() for field, entry in entries.items()}
        gender = gender_var.get()
        security_q = sec_var.get()
        security_a = sec_answer.get()

        if "" in data.values() or gender == "" or security_q == "" or security_a == "":
            messagebox.showerror("Error", "All fields are required!")
            return

        try:
            initial_amt = float(data["initial_amount"])

            conn = connect_db()
            cursor = conn.cursor()

            sql = """INSERT INTO customers 
                (account_no, name, phone, email, age, city, address, occupation,
                 gender, pancard, security_question, dob, guardian_name, ifsc,
                 balance, security_answer)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                data["account_no"], data["name"], data["phone"], data["email"],
                data["age"], data["city"], data["address"], data["occupation"],
                gender, data["pancard"], security_q, data["dob"],
                data["guardian_name"], data["ifsc"],
                initial_amt,    # balance instead of initial_amount
                security_a
            )

            cursor.execute(sql, values)
            conn.commit()

            messagebox.showinfo("Success", "Account Created Successfully")
            create.destroy()

        except mysql.connector.Error as err:
            messagebox.showerror("DB ERROR", str(err))

    # ------------------- BUTTONS -------------------
    tk.Button(create, text="ADD", command=add_customer,
              width=20, bg="green", fg="white").grid(row=row, column=0, pady=20)

    tk.Button(create, text="BACK", command=create.destroy,
              width=20, bg="red", fg="white").grid(row=row, column=1, pady=20)
