from database import conn
from employee import Employee
from manager  import Manager


def find(name):
    return next(
        (e for e in Employee.employees if e.first_name.lower() == name.lower()),
        None
    )


def menu():
    while True:
        print("""
╔══════════════════════════════╗
║      Company HR System       ║
╠══════════════════════════════╣
║  add   - Add new person      ║
║  list  - List all employees  ║
║  show  - Show one employee   ║
║  fire  - Fire an employee    ║
║  move  - Transfer department ║
║  q     - Quit                ║
╚══════════════════════════════╝""")

        choice = input("Enter command: ").strip().lower()

        if choice == "add":
            emp_type = input("Manager (m) or Employee (e)? ").strip().lower()
            fn  = input("First name : ")
            ln  = input("Last name  : ")
            age = int(input("Age        : "))
            dep = input("Department : ")
            sal = float(input("Salary     : "))

            if emp_type == "m":
                mgd = input("Managed department: ")
                Manager(fn, ln, age, dep, sal, mgd)
                print(f">> Manager {fn} added.")
            else:
                Employee(fn, ln, age, dep, sal)
                print(f">> Employee {fn} added.")

        elif choice == "list":
            Employee.list_employees()

        elif choice == "show":
            target = find(input("First name: "))
            if target:
                target.show()
            else:
                print(">> Not found.")

        elif choice == "fire":
            target = find(input("First name: "))
            if target:
                target.fire()
            else:
                print(">> Not found.")

        elif choice == "move":
            target  = find(input("First name    : "))
            new_dep = input("New department: ")
            if target:
                target.transfer(new_dep)
            else:
                print(">> Not found.")

        elif choice == "q":
            print("Goodbye!")
            conn.close()
            break

        else:
            print(">> Unknown command.")


if __name__ == "__main__":
    menu()
