class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            print("Ошибка: зарплата не может быть отрицательной!")
            return
        self._salary = value

emp = Employee("Ya", 50000)
emp.salary = 100
emp.salary = 60000
print(emp.salary)