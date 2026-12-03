class DatabaseConfig:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, db_name, user, password):
        if not hasattr(self, "db_name"):
            self.db_name = db_name
            self.user = user
            self.password = password

conf1 = DatabaseConfig("shop_db", "admin", "123")
conf2 = DatabaseConfig("users_db", "root", "000")

print(conf1 is conf2)
print(conf2.db_name)