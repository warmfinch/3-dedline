class SnakeCaseMeta(type):
    def __new__(mcs, name, bases, dct):
        for attr_name in dct:
            if attr_name.startswith("__") and attr_name.endswith("__"):
                continue
            if any(c.isupper() for c in attr_name):
                raise TypeError(
                    f"Метод {attr_name} должен быть написан в snake_case!"
                )
        return super().__new__(mcs, name, bases, dct)

class GoodCode(metaclass=SnakeCaseMeta):
    def get_data(self):
        pass

try:
    class BadCode(metaclass=SnakeCaseMeta):
        def GetData(self):
            pass
except TypeError as e:
    print(e)