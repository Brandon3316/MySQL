import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host='localhost',
        database='project2',
        user='root',
        password='1@@Brandon15'
    )

table_schemas = {
    'authors': ['auID', 'aName', 'email', 'phone'],
    'customer': ['custID', 'custName', 'zip', 'city', 'state'],
    'publishers': ['pubID', 'pname', 'email', 'phone'],
    'subjects': ['subID', 'sName'],
    'titleauthors': ['titleID', 'auID', 'importance'],
    'titles':['titleID', 'title', 'pubID', 'subID', 'pubDate', 'cover', 'price'],
}

def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

def load_form(selected_table):
    clear_frame(form_frame)
    entries.clear()
    cols = table_schemas[selected_table]
    for i, col in enumerate(cols):
        tk.Label(form_frame, text=col).grid(row=i, column=0, sticky='e', padx=5, pady=3)
        e = tk.Entry(form_frame)
        e.grid(row=i, column=1, padx=5, pady=3)
        entries[col] = e
    load_table(selected_table)

def load_table(table):
    for item in tree.get_children():
        tree.delete(item)
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {table}")
        rows = cursor.fetchall()
        columns = table_schemas[table]

        tree['columns'] = columns
        tree['show'] = 'headings'
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor='center')
        
        for row in rows:
            tree.insert('', tk.END, values=row)
    
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Error loading table: {e}")
    finally:
        conn.close()

def create_record():
    table = selected_table.get()
    values = [entries[col].get() for col in table_schemas[table]]
    try:
        conn = connect_db()
        cursor = conn.cursor()
        placeholders = ', '.join(['%s'] * len(values))
        columns = ', '.join(table_schemas[table])
        query = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
        cursor.execute(query, values)
        conn.commit()
        load_table(table)
        messagebox.showinfo("Success", f"{table} record created.")
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Create failed: {e}")
    finally:
        conn.close()

def retrieve_record():
    table = selected_table.get()
    pk = table_schemas[table][0]
    value = entries[pk].get()
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {table} WHERE {pk} = %s", (value,))
        row = cursor.fetchone()
        if row:
            for i, col in enumerate(table_schemas[table]):
                entries[col].delete(0, tk.END)
                entries[col].insert(0, row[i])
        else:
            messagebox.showinfo("Not Found", f"No record found with {pk} = {value}")
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Retrieve failed: {e}")
    finally:
        conn.close()

def update_record():
    table = selected_table.get()
    pk = table_schemas[table][0]
    values = [entries[col].get() for col in table_schemas[table]]
    try:
        conn = connect_db()
        cursor = conn.cursor()
        set_clause = ', '.join(f"{col} = %s" for col in table_schemas[table][1:])
        query = f"UPDATE {table} SET {set_clause} WHERE {pk} = %s"
        cursor.execute(query, values[1:] + [values[0]])
        conn.commit()
        load_table(table)
        messagebox.showinfo("Success", f"{table} record updated.")
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Update failed: {e}")
    finally:
        conn.close()

def delete_record():
    table = selected_table.get()
    pk = table_schemas[table][0]
    value = entries[pk].get()
    if not value:
        messagebox.showwarning("Warning", f"Select a record or entor a valid {pk} to delete")
        return
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(f"DELETE FROM {table} WHERE {pk} = %s", (value,))
        conn.commit()
        load_table(table)
        for e in entries.values():
            e.delete(0, tk.END)
        messagebox.showinfo("Success", f"{table} record deleted.")
    except mysql.connector.Error as e:
        messagebox.showerror("Error", f"Delete failed: {e}")
    finally:
        conn.close()

def on_row_selected():
    table = selected_table.get()
    selected = tree.focus()
    if selected:
        row_data = tree.item(selected)['values']
        for i, col in enumerate(table_schemas[table]):
            entries[col].delete(0, tk.END)
            entries[col].insert(0, row_data[i])


root = tk.Tk()
root.title("CRUD GUI project2")
root.geometry("1000x650")
root.config(background="gray")

selected_table = tk.StringVar()
selected_table.set('customer')
entries = {}

tk.Label(root, text="Select Table:").pack(pady=5)
table_menu = ttk.Combobox(root, values=list(table_schemas.keys()), textvariable=selected_table, state="readonly")
table_menu.pack()
table_menu.bind("<<ComboboxSelected>>", lambda e: load_form(selected_table.get()))

form_frame = tk.Frame(root)
form_frame.pack(pady=10)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Create", command=create_record, width=12, bg="green").grid(row=0, column=0)
tk.Button(button_frame, text="Retrieve", command=retrieve_record, width=12, bg="yellow").grid(row=0, column=1)
tk.Button(button_frame, text="Update", command=update_record, width=12, bg="blue").grid(row=0, column=2)
tk.Button(button_frame, text="Delete", command=delete_record, width=12, bg="red").grid(row=0, column=3)

tree = ttk.Treeview(root, selectmode="browse")
tree.pack(expand=True, fill='both', padx=10, pady=10)
tree.bind("<<TreeviewSelect>>", lambda e: on_row_selected())

load_form(selected_table.get())
root.mainloop()