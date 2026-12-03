from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    weight: float
    is_available: bool

    def order_cost(self, quantity):
        return self.price * quantity

apple = Product("Apple", 15.0, 0.2, True)
print(apple)
print(apple.order_cost(10))