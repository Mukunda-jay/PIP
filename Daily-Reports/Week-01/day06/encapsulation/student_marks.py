
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks")

    def get_marks(self):
        return self.__marks


student = Student("Arun", 85)

print("Student:", student.name)
print("Original Marks:", student.get_marks())

student.set_marks(95)

print("Updated Marks:", student.get_marks())
