from tkinter import *
from tkinter import messagebox
from dao.student_dao import add_student
from utils.validators import validate_student

def start_app():
    root = Tk()
    root.title("Student Management System")
    root.geometry("700x500")

    # --- Labels ---
    Label(root, text="Roll No").grid(row=0, column=0, padx=10, pady=10)
    Label(root, text="Name").grid(row=1, column=0, padx=10, pady=10)
    Label(root, text="Course").grid(row=2, column=0, padx=10, pady=10)
    Label(root, text="Year").grid(row=3, column=0, padx=10, pady=10)
    Label(root, text="Email").grid(row=4, column=0, padx=10, pady=10)

    # --- Entry Fields ---
    roll = Entry(root)
    name = Entry(root)
    course = Entry(root)
    year = Entry(root)
    email = Entry(root)

    roll.grid(row=0, column=1)
    name.grid(row=1, column=1)
    course.grid(row=2, column=1)
    year.grid(row=3, column=1)
    email.grid(row=4, column=1)

    # --- Add Button ---
    def save_student():
        valid, msg = validate_student(
            roll.get(), name.get(), year.get(), email.get()
        )
        if not valid:
            messagebox.showerror("Validation Error", msg)
            return
        add_student((roll.get(), name.get(), course.get(), year.get(), email.get()))
        messagebox.showinfo("Success", "Student saved")

    Button(root, text="Add Student", command=save_student).grid(row=5, column=0, columnspan=2, pady=20)

    root.mainloop()
