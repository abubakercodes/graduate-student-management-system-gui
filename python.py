import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

FILE_NAME = "Graduate_students.csv"

def save_student(name, age, roll, dept, thesis, research):
    file_exists = os.path.exists(FILE_NAME)
    with open(FILE_NAME, 'a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Age", "Roll No", "Department", "Thesis", "Research"])
        writer.writerow([name, age, roll, dept, thesis, research])

def load_all_students():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, 'r') as file:
        reader = list(csv.reader(file))
        if len(reader) <= 1:
            return []
        return reader[1:]

def add_student():
    name = entry_name.get().strip()
    age = entry_age.get().strip()
    roll = entry_roll.get().strip()
    dept = entry_dept.get().strip()
    thesis = entry_thesis.get().strip()
    research = entry_research.get().strip()

    if not name or not roll:
        messagebox.showwarning("Warning", "Name and roll no is important!")
        return

    for row in load_all_students():
        if row[2] == roll:
            messagebox.showerror("Error", "This roll no is already added!")
            return

    save_student(name, age, roll, dept, thesis, research)
    messagebox.showinfo("Success", f"{name} data is saved successfully!")
    clear_entries()
    view_all_students()

def view_all_students():
    for item in tree.get_children():
        tree.delete(item)
    for row in load_all_students():
        tree.insert("", "end", values=row)

def search_student():
    search_roll = entry_search.get().strip()
    if not search_roll:
        messagebox.showwarning("Warning", "To search enter roll no!")
        return
    for item in tree.get_children():
        tree.delete(item)
    found = False
    for row in load_all_students():
        if row[2].lower() == search_roll.lower():
            tree.insert("", "end", values=row)
            found = True
    if not found:
        messagebox.showinfo("Not Found", "No student found of this roll no!")

def delete_student():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning","First select student from list.")
        return
    roll_to_delete = tree.item(selected[0])['values'][2]
    if not os.path.exists(FILE_NAME):
        return
    with open(FILE_NAME, 'r') as file:
        rows = list(csv.reader(file))
    new_rows = [rows[0]]
    for row in rows[1:]:
        if str(row[2]) != str(roll_to_delete):
            new_rows.append(row)
    with open(FILE_NAME, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(new_rows)
    messagebox.showinfo("Deleted", "Student deleted successfully!")
    view_all_students()

def clear_entries():
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_roll.delete(0, tk.END)
    entry_dept.delete(0, tk.END)
    entry_thesis.delete(0, tk.END)
    entry_research.delete(0, tk.END)

def on_select(event):
    selected = tree.selection()
    if selected:
        vals = tree.item(selected[0])['values']
        clear_entries()
        entry_name.insert(0, vals[0])
        entry_age.insert(0, vals[1])
        entry_roll.insert(0, vals[2])
        entry_dept.insert(0, vals[3])
        entry_thesis.insert(0, vals[4])
        entry_research.insert(0, vals[5])

root = tk.Tk()
root.title("🎓 Graduate Student Management System ")
root.geometry("950x650")
root.configure(bg="#f0f0f0")

tk.Label(root, text="🎓 GRADUATE STUDENT MANAGEMENT SYSTEM", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white", pady=10).pack(fill="x")

form = tk.Frame(root, bg="#f0f0f0", padx=20, pady=10)
form.pack(fill="x")

tk.Label(form, text="Name:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", pady=3)
entry_name = tk.Entry(form, width=30)
entry_name.grid(row=0, column=1, pady=3, padx=5)

tk.Label(form, text="Age:", bg="#f0f0f0").grid(row=0, column=2, sticky="w", pady=3)
entry_age = tk.Entry(form, width=15)
entry_age.grid(row=0, column=3, pady=3, padx=5)

tk.Label(form, text="Roll No:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", pady=3)
entry_roll = tk.Entry(form, width=30)
entry_roll.grid(row=1, column=1, pady=3, padx=5)

tk.Label(form, text="Department:", bg="#f0f0f0").grid(row=1, column=2, sticky="w", pady=3)
entry_dept = tk.Entry(form, width=15)
entry_dept.grid(row=1, column=3, pady=3, padx=5)

tk.Label(form, text="Thesis Title:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", pady=3)
entry_thesis = tk.Entry(form, width=30)
entry_thesis.grid(row=2, column=1, pady=3, padx=5)

tk.Label(form, text="Research Area:", bg="#f0f0f0").grid(row=2, column=2, sticky="w", pady=3)
entry_research = tk.Entry(form, width=15)
entry_research.grid(row=2, column=3, pady=3, padx=5)

btn_frame = tk.Frame(root, bg="#f0f0f0", pady=10)
btn_frame.pack()

tk.Button(btn_frame, text="➕ Add Student", bg="#27ae60", fg="white", font=("Arial", 10, "bold"), width=15, command=add_student).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="👁️ View All", bg="#2980b9", fg="white", font=("Arial", 10, "bold"), width=15, command=view_all_students).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="🗑️ Delete", bg="#e74c3c", fg="white", font=("Arial", 10, "bold"), width=15, command=delete_student).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="🧹 Clear", bg="#7f8c8d", fg="white", font=("Arial", 10, "bold"), width=15, command=clear_entries).grid(row=0, column=3, padx=5)

search_frame = tk.Frame(root, bg="#f0f0f0", pady=5)
search_frame.pack()
tk.Label(search_frame, text="Search by Roll No:", bg="#f0f0f0", font=("Arial", 10, "bold")).pack(side="left", padx=5)
entry_search = tk.Entry(search_frame, width=25)
entry_search.pack(side="left", padx=5)
tk.Button(search_frame, text="🔍 Search", bg="#f39c12", fg="white", font=("Arial", 10, "bold"), command=search_student).pack(side="left", padx=5)

columns = ("Name", "Age", "Roll No", "Department", "Thesis", "Research")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=140)
tree.pack(padx=20, pady=10, fill="both", expand=True)
tree.bind("<<TreeviewSelect>>", on_select)

tk.Label(root, text="Made By Abubaker - Python Developer | Data saved in graduate_students.csv", bg="#f0f0f0", fg="gray").pack(pady=5)

view_all_students()
root.mainloop()