class Employee:
    start_time = "10 AM"
    end_time = "6 PM"

    def change_time(self, new_end_time):
        self.end_time = new_end_time


class Teacher(Employee):
    def __init__(self, subject):
        self.subject = subject


class AdminStaff(Employee):
    def __init__(self, role):
        self.role = role


teacher = Teacher("Maths")
admin = AdminStaff("Cashier")

print("Teacher:", teacher.subject, teacher.start_time, teacher.end_time)
teacher.change_time("5 PM")
print("Teacher's updated end time:", teacher.end_time)
print("Admin staff:", admin.role, admin.start_time, admin.end_time)
