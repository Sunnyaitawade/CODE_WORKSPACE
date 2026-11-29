class Employee:
    def __init__(self, empId, name, dept,sal):
        self.empId = empId
        self.name = name
        self.dept = dept
        self.sal = sal

    def display(self):
        print(f"Employee ID:: {self.empId} Name: {self.name} Dept: {self.dept} Sal: {self.sal}")

def display2(*kwargs):
        for kwarg in kwargs:
            kwarg.display()