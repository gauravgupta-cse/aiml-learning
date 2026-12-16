class Employee:
    def get_designation(self):
        return "Employee"


class Teacher(Employee):
    def get_designation(self):
        return "Teacher"


class AdminStaff(Employee):
    def get_designation(self):
        return "Admin Staff"


employees = [Employee(), Teacher(), AdminStaff()]
for employee in employees:
    print(employee.get_designation())
