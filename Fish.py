from abc import ABC
from Animal import Animal
from Exceptions import InvalidInputException


# noinspection PyPep8Naming
class Fish(Animal, ABC):

    def __init__(self, name, age, x, y, directionH, directionV):
        super().__init__(name, age, x, y, directionH)
        if not isinstance(directionV, int):
            raise InvalidInputException(directionH)  # Set directionH
        if directionV < 0 or directionV > 1:
            raise InvalidInputException(directionV)  # Set directionV
        self.directionV = directionV
        self.width = 8

    def get_directionV(self):
        return self.directionV

    def move(self):
        if self.directionH and self.directionV:  # 1 and 1
            self.x += 1
            self.y -= 1
        elif self.directionH and not self.directionV:  # 1 and 0
            self.x += 1
            self.y += 1
        elif not self.directionH and not self.directionV:  # 0 and 0
            self.x -= 1
            self.y += 1
        elif not self.directionH and self.directionV:  # 0 and 1
            self.x -= 1
            self.y -= 1

    def set_directionV(self, directionV):
        self.directionV = directionV
