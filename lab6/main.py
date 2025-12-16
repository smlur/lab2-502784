class Figure:
    className = "Figure"

    def __init__(self, a, b, c):
        self._a = a
        self._b = b
        self._c = c

    def find_value(self):
        return self._a * self._b * self._c
    
class Shell(Figure):
    def __init__(self, a, b, c, d):
        super().__init__(a, b, c)
        self._d = d

    def find_shell_value(self):
        new_a = self._a - self._d
        new_b = self._b - self._d
        new_c = self._c - self._d
        value = self.find_value()
        return value - new_a * new_b * new_c
    
    def __add__(self, other):
        if type(self) == type(other):
            new_a = (self._a + other._a) // 2
            new_b = (self._b + other._b) // 2
            new_c = (self._c + other._c) // 2
            new_d = (self._d + other._d) // 2
            return Shell(new_a, new_b, new_c, new_d)
        else:
            print("Такое нас еще не научили складывать(")


class FigureGroup(Figure):
    def __init__(self, a, b, c, number):
        super().__init__(a, b, c)
        self._number = number

    def find_total_value(self):
        return self.find_value() * self._number
    
if __name__ == "__main__":
    cube = Figure(2, 2, 2)
    box = Shell(7, 7, 7, 5)
    small_box = Shell(2, 2, 2, 1)
    new_box = box + small_box
    print(type(new_box), new_box.find_shell_value())
    cubeTower = FigureGroup(4, 4, 4, 6)
