import tkinter as tk
from tkinter import messagebox
from pymongo import MongoClient

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["Student_Project"]
collection = db["students"]


# Add Student
def add_student():
    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    if name == "" or age == "" or course == "":
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    student = {
        "name": name,
        "age": age,
        "course": course
    }

    collection.insert_one(student)

    messagebox.showinfo("Success", "Student added successfully!")

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)


# View Students
def view_students():
    students_list.delete(0, tk.END)

    students = collection.find()

    for student in students:
        students_list.insert(
            tk.END,
            f"Name: {student['name']} | Age: {student['age']} | Course: {student['course']}"
        )


# Search Student
def search_student():
    name = name_entry.get()

    if name == "":
        messagebox.showwarning("Warning", "Enter student name!")
        return

    student = collection.find_one({"name": name})

    if student:
        messagebox.showinfo(
            "Student Found",
            f"Name: {student['name']}\n"
            f"Age: {student['age']}\n"
            f"Course: {student['course']}"
        )
    else:
        messagebox.showerror("Not Found", "Student not found!")


# Update Student
def update_student():
    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    if name == "" or age == "" or course == "":
        messagebox.showwarning("Warning", "Fill all fields!")
        return

    result = collection.update_one(
        {"name": name},
        {"$set": {"age": age, "course": course}}
    )

    if result.matched_count > 0:
        messagebox.showinfo("Success", "Student updated successfully!")
    else:
        messagebox.showerror("Error", "Student not found!")


# Delete Student
def delete_student():
    name = name_entry.get()

    if name == "":
        messagebox.showwarning("Warning", "Enter student name!")
        return

    result = collection.delete_one({"name": name})

    if result.deleted_count > 0:
        messagebox.showinfo("Success", "Student deleted successfully!")
    else:
        messagebox.showerror("Error", "Student not found!")


# GUI Window
window = tk.Tk()
window.title("Student Management System")
window.geometry("850x650")
window.configure(bg="#FFF5F7")

# Heading
title = tk.Label(
    window,
    text="Student Management System",
   font=("Arial", 26, "bold"),
    bg="#FFF5F7"
)
title.pack(pady=20)


# Name
tk.Label(
    window,
    text="Student Name:",
    font=("Arial", 12),
    bg="#FFF5F7"
).pack()
name_entry = tk.Entry(window, width=40, font=("Arial", 12))
name_entry.pack(pady=5)


# Age
tk.Label(
    window,
    text="Age:",
    font=("Arial", 12),
    bg="#FFF5F7"
).pack()

age_entry = tk.Entry(window, width=40, font=("Arial", 12))
age_entry.pack(pady=5)


# Course
tk.Label(
    window,
    text="Course:",
    font=("Arial", 12),
    bg="#FFF5F7"
).pack()

course_entry = tk.Entry(window, width=40, font=("Arial", 12))
course_entry.pack(pady=5)


# Buttons
tk.Button(
    window,
    text="Add Student",
    width=20,
    command=add_student,
    font=("Arial", 11, "bold")
).pack(pady=5)

tk.Button(
    window,
    text="View Students",
    width=20,
    command=view_students,
    font=("Arial", 11, "bold")
).pack(pady=5)

tk.Button(
    window,
    text="Search Student",
   width=20,
    command=search_student,
    font=("Arial", 11, "bold")
).pack(pady=5)

tk.Button(
    window,
    text="Update Student",
    width=20,
    command=update_student,
    font=("Arial", 11, "bold")
).pack(pady=5)

tk.Button(
    window,
    text="Delete Student",
    width=20,
    command=delete_student,
    font=("Arial", 11, "bold")
).pack(pady=5)


# Student List
students_list = tk.Listbox(window, width=75, height=8, font=("Arial", 11))
students_list.pack(pady=15)


# Start GUI
window.mainloop()