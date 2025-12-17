import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk

from auth import login
from employee import Employee
from project import Project
from analyzer import SkillGapAnalyzer
from reports import employee_skill_report


# ===================== ROOT WINDOW =====================

root = tk.Tk()
root.title("Employee Project Allocation System")
root.geometry("300x200")


# ===================== HELPER FUNCTIONS =====================

def get_int(prompt):
    value = simpledialog.askstring("Input", prompt, parent=root)
    if value is None:
        raise Exception("Operation cancelled")
    try:
        return int(value)
    except ValueError:
        raise Exception("Please enter a valid number")


def get_str(prompt):
    value = simpledialog.askstring("Input", prompt, parent=root)
    if not value:
        raise Exception("Input cannot be empty")
    return value.strip()


# ===================== TABLE VIEW =====================

def show_table(title, columns, rows):
    win = tk.Toplevel(root)
    win.title(title)
    win.geometry("600x350")

    tree = ttk.Treeview(win, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150)

    for row in rows:
        tree.insert("", tk.END, values=row)

    tree.pack(expand=True, fill="both")


# ===================== HR DASHBOARD ACTIONS =====================

def add_employee_action():
    try:
        Employee.add_employee(
            get_int("Employee ID"),
            get_str("Name"),
            get_str("Role"),
            get_int("Experience (Years)")
        )
        messagebox.showinfo("Success", "Employee Added", parent=root)
    except Exception as e:
        messagebox.showerror("Error", str(e), parent=root)


def add_skills_action():
    try:
        emp_id = get_int("Employee ID")
        skills_input = get_str("Skills (skill:level,skill:level)")

        if not skills_input.strip():
            raise Exception("Skills input cannot be empty")

        skill_list = []

        for s in skills_input.split(","):
            parts = s.split(":")
            if len(parts) != 2:
                raise ValueError(f"Invalid skill format: {s}")

            name = parts[0].strip()
            if not name:
                raise ValueError("Skill name cannot be empty")

            try:
                level = int(parts[1].strip())
            except ValueError:
                raise ValueError("Skill level must be a number")

            if not (1 <= level <= 5):
                raise ValueError("Skill level must be between 1 and 5")

            skill_list.append((name, level))

        Employee.add_multiple_skills(emp_id, skill_list)
        messagebox.showinfo("Success", "Skills Added", parent=root)

    except Exception as e:
        messagebox.showerror("Error", str(e), parent=root)


def view_report_action():
    try:
        data = employee_skill_report()
        show_table(
            "Employee Skill Report",
            ("Name", "Skill", "Level"),
            data
        )
    except Exception as e:
        messagebox.showerror("Error", str(e), parent=root)


# ===================== MANAGER DASHBOARD ACTIONS =====================

def add_project():
    try:
        Project.add_project(
            get_int("Project ID"),
            get_str("Project Name"),
            get_int("Priority")
        )
        messagebox.showinfo("Success", "Project Added", parent=root)
    except Exception as e:
        messagebox.showerror("Error", str(e), parent=root)


def add_project_skills():
    try:
        Project.add_required_skill(
            get_int("Requirement ID"),
            get_int("Project ID"),
            get_str("Skill"),
            get_int("Required Level")
        )
        messagebox.showinfo("Success", "Project Skill Added", parent=root)
    except Exception as e:
        messagebox.showerror("Error", str(e), parent=root)


def analyze_gap():
    try:
        pid = get_int("Project ID")
        data = SkillGapAnalyzer.analyze(pid)

        show_table(
            "Skill Gap Analysis",
            ("Employee ID", "Skill Gap"),
            data
        )
    except Exception as e:
        messagebox.showerror("Error", str(e), parent=root)


def allocate():
    try:
        pid = get_int("Project ID")
        data = SkillGapAnalyzer.allocate_best_employees(pid)

        show_table(
            "Project Allocation",
            ("Employee ID", "Skill Gap"),
            data
        )
    except Exception as e:
        messagebox.showerror("Error", str(e), parent=root)


# ===================== DASHBOARDS =====================

def hr_dashboard():
    hr = tk.Toplevel(root)
    hr.title("HR Dashboard")
    hr.geometry("350x300")

    tk.Button(hr, text="Add Employee", width=30, command=add_employee_action).pack(pady=5)
    tk.Button(hr, text="Add Employee Skills", width=30, command=add_skills_action).pack(pady=5)
    tk.Button(hr, text="View Skill Report", width=30, command=view_report_action).pack(pady=5)
    tk.Button(
        hr, text="Logout", width=30,
        command=lambda: (hr.destroy(), root.deiconify())
    ).pack(pady=5)


def manager_dashboard():
    mgr = tk.Toplevel(root)
    mgr.title("Manager Dashboard")
    mgr.geometry("350x350")

    tk.Button(mgr, text="Add Project", width=30, command=add_project).pack(pady=5)
    tk.Button(mgr, text="Add Project Skills", width=30, command=add_project_skills).pack(pady=5)
    tk.Button(mgr, text="Analyze Skill Gap", width=30, command=analyze_gap).pack(pady=5)
    tk.Button(mgr, text="Allocate Employees", width=30, command=allocate).pack(pady=5)
    tk.Button(
        mgr, text="Logout", width=30,
        command=lambda: (mgr.destroy(), root.deiconify())
    ).pack(pady=5)


# ===================== LOGIN =====================

def login_action():
    try:
        username = simpledialog.askstring("Login", "Username", parent=root)
        password = simpledialog.askstring("Login", "Password", parent=root)

        if not username or not password:
            raise Exception("Login cancelled or empty credentials")

        login_button.config(state="disabled")

        role = login(username, password)

        messagebox.showinfo("Success", "Login Successful", parent=root)

        root.withdraw()
        if role == "HR":
            hr_dashboard()
        else:
            manager_dashboard()

    except Exception as e:
        messagebox.showerror("Error", str(e), parent=root)
        login_button.config(state="normal")


login_button = tk.Button(root, text="Login", width=25, command=login_action)
login_button.pack(pady=50)

root.mainloop()
