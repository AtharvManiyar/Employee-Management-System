import pymysql
from tkinter import messagebox


def connect():
    global conn, mycursor
    try:
        conn = pymysql.connect(host="localhost", user="root", password="Maniyar2005")
        mycursor = conn.cursor()
    except:
        messagebox.showerror("Database Connection Error", "Failed to connect to the database. Please check your connection settings.")
        return 
    
    mycursor.execute("CREATE DATABASE IF NOT EXISTS employee_database")
    mycursor.execute("USE employee_database")
    mycursor.execute("CREATE TABLE IF NOT EXISTS employees (id VARCHAR(255) PRIMARY KEY, name VARCHAR(255), phone VARCHAR(255), role VARCHAR(255), gender VARCHAR(255), salary VARCHAR(255), address VARCHAR(255))")


def fetch():
    mycursor.execute("SELECT * FROM employees")
    result = mycursor.fetchall()
    return result
        

def insert(id, name, phone, role, gender, salary, address):
    try:
        mycursor.execute("INSERT INTO employees VALUES (%s, %s, %s, %s, %s, %s, %s)", (id, name, phone, role, gender, salary, address))
        conn.commit()
        messagebox.showinfo("Success", "Employee added successfully!")
    except:
        messagebox.showerror("Error", "Failed to add employee. Please check the input data and try again.")
        
def id_exists(id):
    mycursor.execute("SELECT id FROM employees WHERE id = %s", (id,))
    return mycursor.fetchone() is not None

def update(id, name, phone, role, gender, salary, address):
    try:
        mycursor.execute("UPDATE employees SET name=%s, phone=%s, role=%s, gender=%s, salary=%s, address=%s WHERE id=%s", (name, phone, role, gender, salary, address, id))
        conn.commit()
        messagebox.showinfo("Success", "Employee updated successfully!")
    except:
        messagebox.showerror("Error", "Failed to update employee. Please check the input data and try again.")
        
def delete(id):
    try:
        mycursor.execute("DELETE FROM employees WHERE id=%s", (id,))
        conn.commit()
        messagebox.showinfo("Success", "Employee deleted successfully!")
    except: 
        messagebox.showerror("Error", "Failed to delete employee. Please check the input data and try again.")

def delete_all():
    try:
        mycursor.execute("DELETE FROM employees")
        conn.commit()
        messagebox.showinfo("Success", "All employees deleted successfully!")
    except: 
        messagebox.showerror("Error", "Failed to delete all employees. Please try again.")
        
def search(search_by, value):
    mycursor.execute(f"SELECT * FROM employees WHERE {search_by} LIKE %s", ('%' + value + '%',))
    result = mycursor.fetchall()
    return result

connect()
    
    