from Crab import Crab
import copy


# noinspection PyPep8Naming
class Shrimp(Crab):

    def __init__(self, name, age, x, y, directionH):
        super().__init__(name, age, x, y, directionH)
        self.height = 3

    shrimp_left = [["*", " ", "*", " ", " ", " ", " "],
                   [" ", "*", "*", "*", "*", "*", "*"],
                   [" ", " ", "*", " ", "*", " ", " "]]

    shrimp_right = [[" ", " ", " ", " ", "*", " ", "*"],
                    ["*", "*", "*", "*", "*", "*", " "],
                    [" ", " ", "*", " ", "*", " ", " "]]

    def get_animal(self):
        if self.get_directionH():
            return copy.copy(self.shrimp_right)
        else:
            return copy.copy(self.shrimp_left)
