class LoggableMixin:
    def log(self, message):
        print(f"[INFO] {self.__class__.__name__}: {message}")

class Employee(LoggableMixin):
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Product(LoggableMixin):
    def __init__(self, name, price):
        self.name = name
        self.price = price

emp = Employee("Manager", 50000)
emp.log("Сотрудник создан")

prod = Product("Apple", 15)
prod.log("Товар добавлен")