from tkinter import *
from tkinter import messagebox
import re

form = Tk()
form.title("Registration Form")
form.geometry("500x600")
form.config(bg="#eef2f7")
form.resizable(False, False)

h1=Label(form,text="REGISTRATION FORM",font=("Calibri",20,"bold"),bg="#eef2f7")
h1.grid(row=0,column=0,columnspan=5,pady=10)


def validation():
    fname = e1.get()
    lname = e2.get()
    age = e3.get()
    phone = e4.get()
    email = e5.get()
    password = e6.get()
    confirm_password = e7.get()

    if fname == "" or lname == "" or phone == "" or email == "" or password == "" or confirm_password == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    if not fname.isalpha() or not lname.isalpha():
        messagebox.showerror("Error", "Name must contain only letters!")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("Error", "Enter valid 10-digit phone number!")
        return

    if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
        messagebox.showerror("Error", "Enter valid email address!")
        return

    if not re.match(r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[!@#$%^&*(),.?":{}|<>]).{8,}$', password):
        messagebox.showerror("Error", "Password must contain uppercase, lowercase, number, special character and be at least 8 characters long!")
        return

    if password != confirm_password:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    messagebox.showinfo("Success", "Registration Successful!")


# First Name

l1=Label(form,text="FIRST NAME",font=("Calibri",15),bg="#eef2f7")
l1.grid(row=1,column=0,padx=40,pady=10,sticky="w")
e1=Entry(form,width=25, font=("Calibri",12), relief="flat", bd=2)
e1.grid(row=1,column=1,pady=10)
#lastname

l2=Label(form,text="LAST NAME",font=("Calibri",15),bg="#eef2f7")
l2.grid(row=2,column=0,padx=40,pady=10,sticky="w")
e2=Entry(form,width=25, font=("Calibri",12), relief="flat", bd=2)
e2.grid(row=2,column=1,pady=10)
#age

l3=Label(form,text="AGE",font=("Calibri",15),bg="#eef2f7")
l3.grid(row=3,column=0,padx=40,pady=10,sticky="w")
e3=Spinbox(form,from_=1,to=110,width=23, font=("Calibri",12), relief="flat", bd=2)
e3.grid(row=3,column=1,pady=10)
#phone

l4=Label(form,text="PHONE NO.",font=("Calibri",15),bg="#eef2f7")
l4.grid(row=4,column=0,padx=40,pady=10,sticky="w")
e4=Entry(form,width=25, font=("Calibri",12), relief="flat", bd=2)
e4.grid(row=4,column=1,pady=10)

l5=Label(form,text="EMAIL ID",font=("Calibri",15),bg="#eef2f7")
l5.grid(row=5,column=0,padx=40,pady=10,sticky="w")
e5=Entry(form,width=25, font=("Calibri",12), relief="flat", bd=2)
e5.grid(row=5,column=1,pady=10)

l6=Label(form,text="PASSWORD",font=("Calibri",15),bg="#eef2f7")
l6.grid(row=6,column=0,padx=40,pady=10,sticky="w")
e6=Entry(form,width=25,show="*", font=("Calibri",12), relief="flat", bd=2)
e6.grid(row=6,column=1,pady=10)

l7=Label(form,text="CONFIRM PASSWORD",font=("Calibri",15),bg="#eef2f7")
l7.grid(row=7,column=0,padx=40,pady=10,sticky="w")
e7=Entry(form,width=25,show="*", font=("Calibri",12), relief="flat", bd=2)
e7.grid(row=7,column=1,pady=10)

# SubmitButton
sb=Button(form,text="Submit",font=("Calibri", 18, "bold"),bg="#4a90e2",fg="white",activebackground="#357abd",width=18,command=validation)
sb.grid(row=8, column=0, columnspan=2, pady=35)

form.mainloop()