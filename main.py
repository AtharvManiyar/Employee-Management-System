from customtkinter import *
from PIL import Image
from tkinter import messagebox

root=CTk()
root.title("Login Page")
root.geometry("1200x700")
root.resizable(False, False)
set_appearance_mode("light")
set_default_color_theme("blue")

def login():
    username = usernameEntry.get()
    password = passwordEntry.get()
    
    if username == "Admin" and password == "12345":
        messagebox.showinfo("Login Successful", "Welcome to the Employee Management System!")
        root.destroy()   #close login window
        import ems       #open main application
    elif username == "" or password == "":
        messagebox.showwarning("Login Failed", "Please enter both username and password.")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

image = CTkImage(Image.open("bg.png"), size=(1200, 700))
imageLabel = CTkLabel(root, image=image, text="")
imageLabel.place(x=0, y=0)

headerLabel = CTkLabel(root, text="Employee Management System", font=("Goudy Old Style", 30, "bold"), text_color="#333", bg_color="#FAFAFA")
headerLabel.place(x=100, y=50)
subHeaderLabel = CTkLabel(root, text="Manage your employees efficiently", font=("Goudy Old Style", 20), text_color="#555", bg_color="#FAFAFA")
subHeaderLabel.place(x=150, y=90)

welcomeLabel = CTkLabel(root, text="Welcome Back!", font=("Goudy Old Style", 35, "bold"), text_color="#333", bg_color="#FAFAFA")
welcomeLabel.place(x=830, y=100)
subwelcomeLabel = CTkLabel(root, text="Please login to continue", font=("Goudy Old Style", 15), text_color="#555", bg_color="#FAFAFA")
subwelcomeLabel.place(x=880, y=140)

usernameLabel = CTkLabel(root, text="Username", font=("Goudy Old Style", 20), text_color="#333", bg_color="#FAFAFA")
usernameLabel.place(x=800, y=180)
usernameEntry = CTkEntry(root, placeholder_text="Enter Your Username", height=40, width=300)
usernameEntry.place(x=800, y=210)

passwordLabel = CTkLabel(root, text="Password", font=("Goudy Old Style", 20), text_color="#333", bg_color="#FAFAFA")
passwordLabel.place(x=800, y=260)
passwordEntry = CTkEntry(root, placeholder_text="Enter Your Password", show="*", height=40, width=300)
passwordEntry.place(x=800, y=290)

loginButton =  CTkButton(root, text="Login", width=300, height=40, fg_color="#4CAF50", hover_color="#45A049", text_color="#FFFFFF", cursor="hand2", command=login)
loginButton.place(x=800, y=360)

root.mainloop()