
class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def compute_salary(self):

        return self.base_salary



class Manager(Employee):
    def __init__(self, name, base_salary, bonus):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def compute_salary(self):
        return self.base_salary + self.bonus



class Developer(Employee):
    def __init__(self, name, base_salary, overtime_hours, overtime_rate):
        super().__init__(name, base_salary)
        self.overtime_hours = overtime_hours
        self.overtime_rate = overtime_rate

    def compute_salary(self):
        overtime_pay = self.overtime_hours * self.overtime_rate
        return self.base_salary + overtime_pay



class Intern(Employee):
    def __init__(self, name, stipend, deduction):
        super().__init__(name, stipend)
        self.deduction = deduction

    def compute_salary(self):
        return self.base_salary - self.deduction



if __name__ == "__main__":
    m = Manager("Hari krishnan (Manager)", 50000, 10000)
    d = Developer("Muarali Hari (Developer)", 40000, 20, 200)
    i = Intern("Laila (Intern)", 15000, 2000)

    employees = [m, d, i]

    for emp in employees:
        print(emp.name, "Monthly Salary:", emp.compute_salary())