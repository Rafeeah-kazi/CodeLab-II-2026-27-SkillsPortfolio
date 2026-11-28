import os
import tkinter as tk
from tkinter import messagebox, simpledialog

# File location and student records
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studentMarks.txt")
students = []


# Load student records from the text file
def load_students():
    global students
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file.readlines() if line.strip()]
        if not lines:
            return
        declared_count = int(lines[0])
        for line in lines[1:]:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) == 6:
                students.append({
                    "code": parts[0],
                    "name": parts[1],
                    "c1": int(parts[2]),
                    "c2": int(parts[3]),
                    "c3": int(parts[4]),
                    "exam": int(parts[5]),
                })
        if len(students) != declared_count:
            messagebox.showwarning(
                "Count Mismatch",
                f"Header declares {declared_count} students, found {len(students)} rows."
            )
    except FileNotFoundError:
        messagebox.showerror("Missing File", "studentMarks.txt was not found.")
    except (ValueError, IndexError):
        messagebox.showerror("Format Error", "Please check the format of studentMarks.txt.")


# Save all student records to the text file
def save_students():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        file.write(f"{len(students)}\n")
        for s in students:
            file.write(f"{s['code']},{s['name']},{s['c1']},{s['c2']},{s['c3']},{s['exam']}\n")


# Calculate coursework and overall marks
def coursework(s):
    return s["c1"] + s["c2"] + s["c3"]


def total_mark(s):
    return coursework(s) + s["exam"]


# Calculate percentage and grade
def percentage(s):
    return (total_mark(s) / 160) * 100


def get_grade(s):
    pct = percentage(s)
    if pct >= 70:
        return "A"
    if pct >= 60:
        return "B"
    if pct >= 50:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


# Format a student's information for display
def format_record(s):
    return (
        f"Student Name:       {s['name']}\n"
        f"Student Number:     {s['code']}\n"
        f"Coursework Total:   {coursework(s)}/60 (C1:{s['c1']}, C2:{s['c2']}, C3:{s['c3']})\n"
        f"Exam Mark:          {s['exam']}/100\n"
        f"Overall Percentage: {percentage(s):.2f}%\n"
        f"Grade:              {get_grade(s)}\n"
    )


# Display information in the output box
def show_output(text):
    output.config(state="normal")
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)
    output.config(state="disabled")


# Find a student using their name or code
def find_student(query):
    q = query.strip().lower()
    for s in students:
        if s["code"].lower() == q or s["name"].lower() == q:
            return s
    return None


# Display all student records and class average
def view_all():
    if not students:
        show_output("No student records available.")
        return
    lines = ["ALL STUDENT RECORDS", "=" * 48, ""]
    for s in students:
        lines.append(format_record(s))
        lines.append("-" * 48)
    avg = sum(percentage(s) for s in students) / len(students)
    lines.extend([
        "",
        "CLASS SUMMARY",
        "=" * 48,
        f"Number of Students:       {len(students)}",
        f"Class Average Percentage: {avg:.2f}%",
    ])
    show_output("\n".join(lines))


# Display an individual student's record
def view_individual():
    query = simpledialog.askstring("2. Individual Record", "Enter student name or code:")
    if not query:
        return
    student = find_student(query)
    if not student:
        messagebox.showinfo("Not Found", f"No student matching '{query}'.")
        return
    show_output(f"INDIVIDUAL STUDENT RECORD\n{'=' * 48}\n\n{format_record(student)}")


# Find and display the student with the highest mark
def show_highest():
    if not students:
        return
    best = max(students, key=total_mark)
    show_output(f"HIGHEST TOTAL SCORE\n{'=' * 48}\n\n{format_record(best)}")


# Find and display the student with the lowest mark
def show_lowest():
    if not students:
        return
    lowest = min(students, key=total_mark)
    show_output(f"LOWEST TOTAL SCORE\n{'=' * 48}\n\n{format_record(lowest)}")import os
import tkinter as tk
from tkinter import messagebox, simpledialog

# File location and student records
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studentMarks.txt")
students = []


# Load student records from the text file
def load_students():
    global students
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file.readlines() if line.strip()]
        if not lines:
            return
        declared_count = int(lines[0])
        for line in lines[1:]:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) == 6:
                students.append({
                    "code": parts[0],
                    "name": parts[1],
                    "c1": int(parts[2]),
                    "c2": int(parts[3]),
                    "c3": int(parts[4]),
                    "exam": int(parts[5]),
                })
        if len(students) != declared_count:
            messagebox.showwarning(
                "Count Mismatch",
                f"Header declares {declared_count} students, found {len(students)} rows."
            )
    except FileNotFoundError:
        messagebox.showerror("Missing File", "studentMarks.txt was not found.")
    except (ValueError, IndexError):
        messagebox.showerror("Format Error", "Please check the format of studentMarks.txt.")


# Save all student records to the text file
def save_students():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        file.write(f"{len(students)}\n")
        for s in students:
            file.write(f"{s['code']},{s['name']},{s['c1']},{s['c2']},{s['c3']},{s['exam']}\n")


# Calculate coursework and overall marks
def coursework(s):
    return s["c1"] + s["c2"] + s["c3"]


def total_mark(s):
    return coursework(s) + s["exam"]


# Calculate percentage and grade
def percentage(s):
    return (total_mark(s) / 160) * 100


def get_grade(s):
    pct = percentage(s)
    if pct >= 70:
        return "A"
    if pct >= 60:
        return "B"
    if pct >= 50:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


# Format a student's information for display
def format_record(s):
    return (
        f"Student Name:       {s['name']}\n"
        f"Student Number:     {s['code']}\n"
        f"Coursework Total:   {coursework(s)}/60 (C1:{s['c1']}, C2:{s['c2']}, C3:{s['c3']})\n"
        f"Exam Mark:          {s['exam']}/100\n"
        f"Overall Percentage: {percentage(s):.2f}%\n"
        f"Grade:              {get_grade(s)}\n"
    )


# Display information in the output box
def show_output(text):
    output.config(state="normal")
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)
    output.config(state="disabled")


# Find a student using their name or code
def find_student(query):
    q = query.strip().lower()
    for s in students:
        if s["code"].lower() == q or s["name"].lower() == q:
            return s
    return None


# Display all student records and class average
def view_all():
    if not students:
        show_output("No student records available.")
        return
    lines = ["ALL STUDENT RECORDS", "=" * 48, ""]
    for s in students:
        lines.append(format_record(s))
        lines.append("-" * 48)
    avg = sum(percentage(s) for s in students) / len(students)
    lines.extend([
        "",
        "CLASS SUMMARY",
        "=" * 48,
        f"Number of Students:       {len(students)}",
        f"Class Average Percentage: {avg:.2f}%",
    ])
    show_output("\n".join(lines))


# Display an individual student's record
def view_individual():
    query = simpledialog.askstring("2. Individual Record", "Enter student name or code:")
    if not query:
        return
    student = find_student(query)
    if not student:
        messagebox.showinfo("Not Found", f"No student matching '{query}'.")
        return
    show_output(f"INDIVIDUAL STUDENT RECORD\n{'=' * 48}\n\n{format_record(student)}")


# Find and display the student with the highest mark
def show_highest():
    if not students:
        return
    best = max(students, key=total_mark)
    show_output(f"HIGHEST TOTAL SCORE\n{'=' * 48}\n\n{format_record(best)}")


# Find and display the student with the lowest mark
def show_lowest():
    if not students:
        return
    lowest = min(students, key=total_mark)
    show_output(f"LOWEST TOTAL SCORE\n{'=' * 48}\n\n{format_record(lowest)}")