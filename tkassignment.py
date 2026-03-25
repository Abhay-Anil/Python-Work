import tkinter as tk
from tkinter import messagebox
import mysql.connector


class EmployeeSystem:

    def __init__(self, root):
        self.root = root
        self.root.title("Employee Registration System")
        self.root.geometry("600x650") 

    
    
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                port=3307
            )
            self.cursor = self.conn.cursor()
            self.cursor.execute("CREATE DATABASE IF NOT EXISTS employee_db")
            self.conn.database = "employee_db"  
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    emp_id INT PRIMARY KEY,
                    emp_name VARCHAR(100),
                    department VARCHAR(100),
                    salary FLOAT
                )
            """)
        except mysql.connector.Error as e:
            messagebox.showerror("DB Connection Error", str(e))
            root.destroy()
            return

        fields = [("Employee ID", "emp_id"), ("Employee Name", "emp_name"),
                  ("Department", "department"), ("Salary", "salary")]
        self.entries = {}
        for label, key in fields:
            tk.Label(root, text=label).pack(pady=5)
            entry = tk.Entry(root)
            entry.pack()
            self.entries[key] = entry

        for text, cmd in [
            ("Add Employee", self.add_employee),
            ("View Employees", self.view_employee),
            ("Update Employee", self.update_employee),
            ("Delete Employee", self.delete_employee),
            ("Clear", self.clear_fields),
        ]:
            tk.Button(root, text=text, command=cmd, width=20).pack(pady=3)

        # Display Area
        self.text_area = tk.Text(root, height=10, width=65)
        self.text_area.pack(pady=10)

    def get_fields(self):
        """Returns (emp_id, emp_name, department, salary) with validation."""
        emp_id_str = self.entries["emp_id"].get().strip()
        emp_name = self.entries["emp_name"].get().strip()
        department = self.entries["department"].get().strip()
        salary_str = self.entries["salary"].get().strip()

        if not emp_id_str:
            messagebox.showerror("Validation Error", "Employee ID is required.")
            return None

        try:
            emp_id = int(emp_id_str)  
        except ValueError:
            messagebox.showerror("Validation Error", "Employee ID must be a whole number.")
            return None

        if not emp_name:
            messagebox.showerror("Validation Error", "Employee Name is required.")
            return None

        salary = None
        if salary_str:
            try:
                salary = float(salary_str)   
            except ValueError:
                messagebox.showerror("Validation Error", "Salary must be a number.")
                return None

        return emp_id, emp_name, department, salary

    def add_employee(self):
        fields = self.get_fields()
        if fields is None:
            return
        emp_id, emp_name, department, salary = fields
        try:
            self.cursor.execute(
                "INSERT INTO employees VALUES (%s, %s, %s, %s)",
                (emp_id, emp_name, department, salary)
            )
            self.conn.commit()
            messagebox.showinfo("Success", "Employee added successfully.")
            self.clear_fields()
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", f"Employee ID {emp_id} already exists.")
        except mysql.connector.Error as e:
            messagebox.showerror("DB Error", str(e))

    def view_employee(self):
        self.text_area.delete(1.0, tk.END)
        self.cursor.execute("SELECT * FROM employees")
        rows = self.cursor.fetchall()
        if not rows:
            self.text_area.insert(tk.END, "No employees found.\n")
            return
        header = f"{'ID':<8} {'Name':<20} {'Department':<20} {'Salary':>10}\n"
        self.text_area.insert(tk.END, header)
        self.text_area.insert(tk.END, "-" * 60 + "\n")
        for emp_id, name, dept, salary in rows:
            line = f"{emp_id:<8} {name:<20} {dept:<20} {str(salary):>10}\n"
            self.text_area.insert(tk.END, line)

    def update_employee(self):
        fields = self.get_fields()
        if fields is None:
            return
        emp_id, emp_name, department, salary = fields
        try:
            self.cursor.execute(
                "UPDATE employees SET emp_name=%s, department=%s, salary=%s WHERE emp_id=%s",
                (emp_name, department, salary, emp_id)
            )
            self.conn.commit()
            if self.cursor.rowcount == 0:
                messagebox.showwarning("Not Found", f"No employee with ID {emp_id}.")
            else:
                messagebox.showinfo("Success", "Employee updated successfully.")
        except mysql.connector.Error as e:
            messagebox.showerror("DB Error", str(e))

    def delete_employee(self):
        emp_id_str = self.entries["emp_id"].get().strip()
        if not emp_id_str:
            messagebox.showerror("Validation Error", "Enter an Employee ID to delete.")
            return
        try:
            emp_id = int(emp_id_str)
        except ValueError:
            messagebox.showerror("Validation Error", "Employee ID must be a number.")
            return

        confirm = messagebox.askyesno("Confirm", f"Delete employee ID {emp_id}?")
        if not confirm:
            return

        try:
            self.cursor.execute("DELETE FROM employees WHERE emp_id=%s", (emp_id,))
            self.conn.commit()
            if self.cursor.rowcount == 0:
                messagebox.showwarning("Not Found", f"No employee with ID {emp_id}.")
            else:
                messagebox.showinfo("Success", "Employee deleted successfully.")
                self.clear_fields()
        except mysql.connector.Error as e:
            messagebox.showerror("DB Error", str(e))

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def on_close(self):
        try:
            self.cursor.close()
            self.conn.close()
        except Exception:
            pass
        self.root.destroy()


root = tk.Tk()
app = EmployeeSystem(root)
root.mainloop()