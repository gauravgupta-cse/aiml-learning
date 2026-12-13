class student:
    PI=3.1
    def __init__(self,name,cgpa):
        self.PI=3.14
        self.name=name
        self.cgpa=cgpa

    def get_cgpa(self):
        return self.cgpa

stud1=student("gaurav",8.0)
print(stud1.name,stud1.cgpa)
print(stud1.get_cgpa)
