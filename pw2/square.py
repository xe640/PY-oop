import math

class square:

    side : float = 0

    def __init__(self, sideLength : float) -> None:
        self.side = sideLength

    def perimeter(self) -> float:
        return 4 * self.side

    def area(self) -> float:
        return self.side * self.side

    def diagonal(self) -> float:
        return math.sqrt(self.side ** 2 + self.side ** 2)

sq = square(20)
print("perimeter: ", sq.perimeter())
print("area: ", sq.area())
print("diagonal", sq.diagonal())