class Student:
    school_name = 'ABC college'

    def __init__(self, student_name, roll_number,age,course):
        self.student_name = student_name,
        self.roll_number = roll_number,
        self.age = age,
        self.course = course


    def display(self):
        print(f" {self.student_name} 's roll number is: {self.roll_number} age: {self.age} course: {self.course}")


