from database import conn, cursor


class Employee:
    employees = []

    def __init__(self, first_name, last_name, age, department, salary):
        self.first_name  = first_name
        self.last_name   = last_name
        self.age         = age
        self.department  = department
        self.salary      = salary

        Employee.employees.append(self)

        cursor.execute("""
            INSERT INTO employee (first_name, last_name, age, department, salary, type)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (first_name, last_name, age, department, salary, "employee"))
        conn.commit()
        self.id = cursor.lastrowid

    def transfer(self, new_department):
        self.department = new_department
        cursor.execute(
            "UPDATE employee SET department = ? WHERE id = ?",
            (new_department, self.id)
        )
        conn.commit()
        print(f">> {self.first_name} transferred to {new_department}.")

    def fire(self):
        Employee.employees.remove(self)
        cursor.execute("DELETE FROM employee WHERE id = ?", (self.id,))
        conn.commit()
        print(f">> {self.first_name} {self.last_name} has been fired.")

    def show(self):
        print("─" * 35)
        print(f"  Name       : {self.first_name} {self.last_name}")
        print(f"  Age        : {self.age}")
        print(f"  Department : {self.department}")
        print(f"  Salary     : {self.salary}")
        print("─" * 35)

    @staticmethod
    def list_employees():
        cursor.execute("SELECT * FROM employee")
        rows = cursor.fetchall()
        if not rows:
            print("No employees found.")
            return
        print("─" * 65)
        for row in rows:
            print(
                f"  [{row[0]}] {row[1]} {row[2]} | "
                f"Age: {row[3]} | Dept: {row[4]} | "
                f"Salary: {row[5]} | Type: {row[6]}"
            )
        print("─" * 65)
