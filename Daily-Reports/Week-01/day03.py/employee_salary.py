
class Employee:
    def __init__(self, name, basic_salary, bonus, deductions):
        self.name = name
        self.basic_salary = basic_salary
        self.bonus = bonus
        self.deductions = deductions

    def calculate_salary(self):
        final_salary = self.basic_salary + self.bonus - self.deductions
        return final_salary

    def display_salary(self):
        print("Employee:", self.name)
        print("Basic Salary:", self.basic_salary)
        print("Bonus:", self.bonus)
        print("Deductions:", self.deductions)
        print("Final Salary:", self.calculate_salary())


emp1 = Employee("Arun", 30000, 5000, 2000)
emp1.display_salary()
