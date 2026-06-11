from database import conn, cursor
from employee import Employee


class Manager(Employee):

    def __init__(self, first_name, last_name, age, department, salary, managed_department):
        super().__init__(first_name, last_name, age, department, salary)
        self.managed_department = managed_department
        cursor.execute(
            "UPDATE employee SET type = ? WHERE id = ?",
            ("manager", self.id)
        )
        conn.commit()

    def show(self):
        print("─" * 35)
        print(f"  Name       : {self.first_name} {self.last_name}")
        print(f"  Age        : {self.age}")
        print(f"  Department : {self.department}")
        print(f"  Manages    : {self.managed_department}")
        print(f"  Salary     : CONFIDENTIAL")
        print("─" * 35)
