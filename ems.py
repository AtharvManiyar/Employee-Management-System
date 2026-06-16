from customtkinter import *
from PIL import Image
from tkinter import ttk, messagebox

import database

#Function to handle database Operations
def clear(value=False):
    if value:
        tree.selection_remove(tree.focus())
    idEntry.delete(0, END)
    nameEntry.delete(0, END)
    phoneEntry.delete(0, END)
    roleBox.set("Select Role")
    genderBox.set("Select Gender")
    salaryEntry.delete(0, END)
    addressEntry.delete(0, END)
    
def selection(event):
    selected = tree.selection()
    if selected:
        row = tree.item(selected)['values']
        clear()
        idEntry.insert(0, row[0])
        nameEntry.insert(0, row[1])
        phoneEntry.insert(0, row[2])
        roleBox.set(row[3])
        genderBox.set(row[4])
        salaryEntry.insert(0, row[5])   
        addressEntry.insert(0, row[6])
        
def update_employee():
    selected_iteam = tree.selection()
    if not selected_iteam:
        messagebox.showwarning("Selection Error", "Please select an employee to update.")
    else:
        database.update(idEntry.get(), nameEntry.get(), phoneEntry.get(), roleBox.get(), genderBox.get(), salaryEntry.get(), addressEntry.get())
        clear()
        tree_view()
        
def delete_employee():
    seleted_iteam = tree.selection()
    if not seleted_iteam:
        messagebox.showwarning("Selection Error", "Please select an employee to delete.")
    else:
        database.delete(idEntry.get())
        clear()
        tree_view()
        
def delete_all_employees():
    if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete all employees? This action cannot be undone."):
        database.delete_all()
        clear()
        tree_view()

def tree_view():
    employees = database.fetch()
    tree.delete(*tree.get_children())

    for employee in employees:
        tree.insert("", "end", values=employee)

def add_employee():
    if idEntry.get() == "" or nameEntry.get() == "" or phoneEntry.get() == "" or roleBox.get() == "Search By" or genderBox.get() == "Search By" or salaryEntry.get() == "" or addressEntry.get() == "":
        messagebox.showwarning("Input Error", "Please fill in all fields.")
    elif database.id_exists(idEntry.get()):
        messagebox.showerror("Duplicate ID", "An employee with this ID already exists. Please use a unique ID.")
    elif not idEntry.get().startswith("EMP"):
        messagebox.showerror("Input Error", "Employee ID must start with 'EMP'. Please enter a valid ID.")
    else:
        database.insert(idEntry.get(), nameEntry.get(), phoneEntry.get(), roleBox.get(), genderBox.get(), salaryEntry.get(), addressEntry.get())
        clear()
        tree_view()
        
def search_employee():
    if searchEntry.get() == "":
        messagebox.showerror("Input Error", "Please Enter a Value.")
    elif searchBox.get() == "Search By":
        messagebox.showerror("Input Error", "Please Select a option.")    
    else:
        search_results = database.search(searchBox.get(), searchEntry.get())
        tree.delete(*tree.get_children())
        for employee in search_results:
            tree.insert("", "end", values=employee)
            
def show_all_employees():
    tree_view()
        
window=CTk()
window.title("Employee Management System")
window.geometry("1400x800+50+20")
window.resizable(False, False)
window.grid_columnconfigure(1, weight=1)
window.grid_rowconfigure(1, weight=1)
set_appearance_mode("light")
set_default_color_theme("blue")

image = CTkImage(Image.open("dashboard.jpg"), size=(1400, 180))
imageLabel = CTkLabel(window, image=image, text="")
imageLabel.grid(row=0, column=0, columnspan=2)

leftFrame = CTkFrame(
    window,
    width=450,
    height=550,
    corner_radius=15
)
leftFrame.grid(row=1, column=0, padx=15, pady=15, sticky="ns")
leftFrame.grid_propagate(False)

headerLabel = CTkLabel(leftFrame, text="Add New Employee", font=("Arial", 20, "bold"), text_color="#333")
headerLabel.grid(row=0, column=0, columnspan=2, pady=20)

idLabel = CTkLabel(leftFrame, text="ID", font=("Arial", 20, "bold"), text_color="#333")
idLabel.grid(row=1, column=0, padx=20, pady=10, sticky="w")
idEntry = CTkEntry(leftFrame, placeholder_text="Enter Employee ID", width=200)
idEntry.grid(row=1, column=1, padx=20, pady=10, sticky="w")

nameLabel = CTkLabel(leftFrame, text="Name", font=("Arial", 20, "bold"), text_color="#333")
nameLabel.grid(row=2, column=0, padx=20, pady=10, sticky="w")
nameEntry = CTkEntry(leftFrame, placeholder_text="Enter Employee Name", width=200)
nameEntry.grid(row=2, column=1, padx=20, pady=10, sticky="w")

phoneLabel = CTkLabel(leftFrame, text="Phone No.", font=("Arial", 20, "bold"), text_color="#333")
phoneLabel.grid(row=3, column=0, padx=20, pady=10, sticky="w")
phoneEntry = CTkEntry(leftFrame, placeholder_text="Enter Employee Phone No.", width=200)
phoneEntry.grid(row=3, column=1, padx=20, pady=10, sticky="w")

roleLabel = CTkLabel(leftFrame, text="Role", font=("Arial", 20, "bold"), text_color="#333")
roleLabel.grid(row=4, column=0, padx=20, pady=10, sticky="w")
roleBox = CTkOptionMenu(leftFrame, values=["Manager", "Developer", "Designer", "Tester", "Accountant", "HR", "Receptionist", "Intern"], width=200, state="readonly")
roleBox.grid(row=4, column=1, padx=20, pady=10, sticky="w")

genderLabel = CTkLabel(leftFrame, text="Gender", font=("Arial", 20, "bold"), text_color="#333")
genderLabel.grid(row=5, column=0, padx=20, pady=10, sticky="w")
genderBox = CTkOptionMenu(leftFrame, values=["Male", "Female", "Other"], width=200, state="readonly")
genderBox.grid(row=5, column=1, padx=20, pady=10, sticky="w")

salaryLabel = CTkLabel(leftFrame, text="Salary", font=("Arial", 20, "bold"), text_color="#333")
salaryLabel.grid(row=6, column=0, padx=20, pady=10, sticky="w")
salaryEntry = CTkEntry(leftFrame, placeholder_text="Enter Employee Salary", width=200)
salaryEntry.grid(row=6, column=1, padx=20, pady=10, sticky="w")

addressLabel = CTkLabel(leftFrame, text="Address", font=("Arial", 20, "bold"), text_color="#333")
addressLabel.grid(row=7, column=0, padx=20, pady=10, sticky="w")
addressEntry = CTkEntry(leftFrame, placeholder_text="Enter Employee Address", width=200)
addressEntry.grid(row=7, column=1, padx=20, pady=10, sticky="w")



rightFrame = CTkFrame(
    window,
    width=1000,
    height=550,
    corner_radius=15
)
rightFrame.grid(row=1, column=1, padx=15, pady=15, sticky="nsew")
rightFrame.grid_propagate(False)

searchOption = ["ID", "Name", "Phone No.", "Role", "Gender", "Salary", "Address"]
searchBox = CTkOptionMenu(rightFrame, values=searchOption, width=200, state="readonly")
searchBox.grid(row=0, column=0, padx=20, pady=20, sticky="w")
searchBox.set("Search By")  # Set default value for the search box
searchEntry = CTkEntry(rightFrame,  width=200)
searchEntry.grid(row=0, column=1, padx=20, pady=20, sticky="w")

searchButton = CTkButton(rightFrame, text="Search", width=100, height=30, fg_color="#4CAF50", hover_color="#45A049", text_color="#FFFFFF", cursor="hand2", command= search_employee)
searchButton.grid(row=0, column=2, padx=20, pady=20, sticky="w")

showAllButton = CTkButton(rightFrame, text="Show All", width=100, height=30, fg_color="#2196F3", hover_color="#1976D2", text_color="#FFFFFF", cursor="hand2", command= show_all_employees)
showAllButton.grid(row=0, column=3, padx=20, pady=20, sticky="w")

tree=ttk.Treeview(rightFrame, columns=("ID", "Name", "Phone No.", "Role", "Gender", "Salary", "Address"), show="headings")
tree.grid(
    row=1,
    column=0,
    columnspan=4,
    padx=20,
    pady=20,
    sticky="nsew"
)

rightFrame.grid_rowconfigure(1, weight=1)
tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Phone No.", text="Phone No.")
tree.heading("Role", text="Role")
tree.heading("Gender", text="Gender")
tree.heading("Salary", text="Salary")
tree.heading("Address", text="Address")

tree.column("ID", width=50)
tree.column("Name", width=150)
tree.column("Phone No.", width=100)
tree.column("Role", width=100)  
tree.column("Gender", width=80)
tree.column("Salary", width=100)
tree.column("Address", width=200)
tree.grid(row=1, column=0, columnspan=4, padx=20, pady=20)

style = ttk.Style()
style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#4CAF50")
style.configure("Treeview", font=("Arial", 10), background="#FAFAFA", foreground="#333", fieldbackground="#FAFAFA")
style.configure("Treeview", rowheight=25, font=("Arial", 12), background="#FAFAFA", fieldbackground="#FAFAFA")

#Scrollbar for the treeview
scrollBar = ttk.Scrollbar(rightFrame, orient="vertical", command=tree.yview)
scrollBar.grid(row=1, column=4, sticky="ns")

tree.configure(yscrollcommand=scrollBar.set)

#Buttons for Add, Update, Delete
buttonFrame = CTkFrame(
    window,
    height=70,
    fg_color="transparent"
)
buttonFrame.grid(
    row=2,
    column=0,
    columnspan=2,
    pady=10
)

newButton = CTkButton(buttonFrame, text="New Employee", width=150, height=30, fg_color="#4CAF50", hover_color="#45A049", text_color="#FFFFFF", cursor="hand2", command= lambda: clear(True))
newButton.grid(row=0, column=0, padx=20, pady=10)

addButton = CTkButton(buttonFrame, text="Add Employee",command=add_employee, width=150, height=30, fg_color="#4CAF50", hover_color="#45A049", text_color="#FFFFFF", cursor="hand2")
addButton.grid(row=0, column=1, padx=20, pady=10)

updateButton = CTkButton(buttonFrame, text="Update Employee", width=150, height=30, fg_color="#2196F3", hover_color="#1976D2", text_color="#FFFFFF", cursor="hand2", command=update_employee)
updateButton.grid(row=0, column=2, padx=20, pady=10)

deleteButton = CTkButton(buttonFrame, text="Delete Employee", width=150, height=30, fg_color="#F44336", hover_color="#D32F2F", text_color="#FFFFFF", cursor="hand2", command=delete_employee)
deleteButton.grid(row=0, column=3, padx=20, pady=10)

deleteAllButton = CTkButton(buttonFrame, text="Delete All", width=150, height=30, fg_color="#F44336", hover_color="#D32F2F", text_color="#FFFFFF", cursor="hand2", command=delete_all_employees)
deleteAllButton.grid(row=0, column=4, padx=20, pady=10)


tree_view()
window.bind('<ButtonRelease-1>', selection)

window.mainloop()