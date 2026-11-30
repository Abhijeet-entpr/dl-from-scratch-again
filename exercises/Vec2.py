class Vec2:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vec2(self.x + other.x , self.y + other.y)

    def __sub__(self, other):
        return Vec2(self.x - other.x , self.y - other.y)

    def __mul__(self, other):
        if isinstance(other, (int,float)):
            return Vec2(self.x * other, self.y * other)
        else:
             return Vec2(self.x * other.x, self.y * other.y)
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Vec2({self.x}, {self.y})"

    def __len__(self):
        return 2
    
    def __rmul__(self, x):
        return self.__mul__(x)
    

a = Vec2(1, 90)
b = Vec2(3, 67)

assert a + b == Vec2(4, 157), f"Add Expected (4, 157) giving {a+b}"

assert a - b == Vec2(-2, 23), f"Sub Expected (-2, 23) giving {a-b}"

assert a * b == Vec2(3, 6030), f"Mul Expected (3, 6030) giving {a*b}"

assert 2 * a == Vec2(2, 180), f"RMul Expected (2, 180) giving {2*a}"

assert len(a) == 2

print("All assertions passed")