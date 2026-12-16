class Teacher:
    def __init__(self, salary, **kwargs):
        super().__init__(**kwargs)
        self.salary = salary


class Student:
    def __init__(self, academic_fee, **kwargs):
        super().__init__(**kwargs)
        self.academic_fee = academic_fee


class TeachingAssistant(Teacher, Student):
    def __init__(self, name, salary, academic_fee):
        super().__init__(salary=salary, academic_fee=academic_fee)
        self.name = name


ta = TeachingAssistant("Gaurav", 20000, 1400)
print(ta.name, ta.salary, ta.academic_fee)
print("MRO:", [class_.__name__ for class_ in TeachingAssistant.__mro__])
