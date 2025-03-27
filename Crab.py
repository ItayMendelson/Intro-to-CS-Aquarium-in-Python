from Animal import Animal
from abc import ABC


# noinspection PyPep8Naming
class Crab(Animal, ABC):

    def __init__(self, name, age, x, y, directionH):
        super().__init__(name, age, x, y, directionH)
        self.width = 7

    def move(self):
        if self.get_directionH():  # Go right
            self.x += 1
        else:  # Go left
            self.x -= 1
