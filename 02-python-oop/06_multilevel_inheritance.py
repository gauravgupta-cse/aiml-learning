class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no


class CollegeStudent(Student):
    def __init__(self, name, roll_no, section):
        super().__init__(name, roll_no)
        self.section = section


student = CollegeStudent("Gaurav", 1, "CSE-23")
print(student.name, student.roll_no, student.section)
