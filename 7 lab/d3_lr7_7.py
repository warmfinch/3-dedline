class Vector3D:
    __slots__ = ("x", "y", "z")

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

v = Vector3D(1, 2, 3)
print(hasattr(v, "__dict__"))

try:
    v.color = "red"
except AttributeError as e:
    print(f"AttributeError: {e}")