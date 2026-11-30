
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display_details(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)


student1 = Student("Rahul", 101, [85, 90, 95])

student1.display_details()
print("Average Marks:", student1.calculate_average())
