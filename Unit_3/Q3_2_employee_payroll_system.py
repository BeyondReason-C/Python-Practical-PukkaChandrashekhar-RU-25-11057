# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 3 - Object-Oriented Programming in Python
# Question  : 3.2 - University Employee & Payroll System
"""
Inheritance, method overriding and polymorphism.
Employee (base) -> FullTimeEmployee, PartTimeEmployee, Intern
A mixed list of objects is processed polymorphically to print the payroll.
"""


class Employee:
    """Base class."""
    role = "Employee"

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"  ID: {self.emp_id:<6} Name: {self.name:<18} Dept: {self.department:<12} "
              f"Role: {self.role:<10} Salary: Rs. {self.calculate_salary():>10,.2f}")


class FullTimeEmployee(Employee):
    role = "Full-Time"
    HRA_RATE = 0.20
    DA_RATE = 0.10

    def __init__(self, emp_id, name, department, base_salary, bonus=0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = base_salary * self.HRA_RATE
        self.da = base_salary * self.DA_RATE
        self.bonus = bonus

    def calculate_salary(self):                       # overridden
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):                           # overridden
        super().display_info()
        print(f"{'':>10}Basic {self.base_salary:,.2f} + HRA {self.hra:,.2f} + DA {self.da:,.2f} + Bonus {self.bonus:,.2f}")


class PartTimeEmployee(Employee):
    role = "Part-Time"

    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):                       # overridden
        return self.hourly_rate * self.hours_worked

    def display_info(self):                           # overridden
        super().display_info()
        print(f"{'':>10}Rate Rs. {self.hourly_rate:,.2f}/hr x {self.hours_worked} hrs")


class Intern(Employee):
    role = "Intern"

    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_percent = attendance_percent

    def calculate_salary(self):                       # overridden
        return self.base_salary * (self.attendance_percent / 100)

    def display_info(self):                           # overridden
        super().display_info()
        print(f"{'':>10}Stipend Rs. {self.base_salary:,.2f} x attendance {self.attendance_percent}%")


def read_float(prompt, minimum=0.0, maximum=None):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  Please enter a valid number.")
            continue
        if value < minimum or (maximum is not None and value > maximum):
            print(f"  Value must be between {minimum} and {maximum if maximum is not None else 'infinity'}.")
            continue
        return value


def add_employee(employees):
    print("  Type: 1) Full-Time  2) Part-Time  3) Intern")
    kind = input("  Choose type: ").strip()
    if kind not in ("1", "2", "3"):
        print("  Invalid type.")
        return
    emp_id = input("  Employee ID  : ").strip()
    if any(e.emp_id == emp_id for e in employees):
        print("  That ID already exists.")
        return
    name = input("  Name         : ").strip().title()
    dept = input("  Department   : ").strip().title()
    if not (emp_id and name and dept):
        print("  All fields are required.")
        return
    if kind == "1":
        employees.append(FullTimeEmployee(emp_id, name, dept, read_float("  Basic salary : "), read_float("  Bonus        : ")))
    elif kind == "2":
        employees.append(PartTimeEmployee(emp_id, name, dept, read_float("  Hourly rate  : "), read_float("  Hours worked : ")))
    else:
        employees.append(Intern(emp_id, name, dept, read_float("  Stipend      : "), read_float("  Attendance % : ", 0, 100)))
    print("  Employee added.")


def payroll_report(employees):
    print("\n" + "=" * 72)
    print(f"{'MONTHLY PAYROLL REPORT - UNIVERSITY':^72}")
    print("=" * 72)
    total = 0.0
    for emp in employees:                              # polymorphism: same call, different behaviour
        emp.display_info()
        total += emp.calculate_salary()
    print("-" * 72)
    by_role = {}
    for emp in employees:
        by_role[emp.role] = by_role.get(emp.role, 0) + emp.calculate_salary()
    for role, amount in by_role.items():
        print(f"  {role:<12} total : Rs. {amount:>12,.2f}")
    print("-" * 72)
    print(f"  Employees: {len(employees)}   TOTAL MONTHLY EXPENDITURE: Rs. {total:,.2f}")
    print("=" * 72)


def main():
    employees = [
        FullTimeEmployee("FT101", "Dr. Anita Sharma", "Computer Sc.", 85000, 10000),
        FullTimeEmployee("FT102", "Prof. Rajesh Verma", "Mathematics", 72000, 5000),
        PartTimeEmployee("PT201", "Neha Gupta", "English", 800, 60),
        PartTimeEmployee("PT202", "Amit Singh", "Physics", 950, 45),
        Intern("IN301", "Riya Patel", "Admin Office", 12000, 92),
        Intern("IN302", "Karan Mehta", "Library", 10000, 78.5),
    ]
    print("Sample data for 6 employees (3 types) has been loaded.")
    while True:
        print("\n  1. Add employee   2. Generate payroll report   3. Exit")
        choice = input("  Enter choice: ").strip()
        if choice == "1":
            add_employee(employees)
        elif choice == "2":
            payroll_report(employees)
        elif choice == "3":
            print("  Goodbye!")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram terminated.")
