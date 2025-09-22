# Viết class Employee (lương cơ bản + thưởng).
class Employee:
    def __init__(self, name, salary, bonus=0):
        self.name = name
        self.salary = salary
        self.bonus = bonus

    def total_salary(self):
        return self.salary + self.bonus

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Bonus: {self.bonus}")
        print(f"Total Salary: {self.total_salary()}")

emp = Employee("Nguyen Van A", 5000000, 1000000)
emp.display_info()