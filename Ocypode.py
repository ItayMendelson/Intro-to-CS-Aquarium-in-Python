from Crab import Crab
import copy


# noinspection PyPep8Naming
class Ocypode(Crab):

    def __init__(self, name, age, x, y, directionH):
        super().__init__(name, age, x, y, directionH)
        self.height = 4

    ocypode_repr = [[" ", "*", " ", " ", " ", "*", " "],
                    [" ", " ", "*", "*", "*", " ", " "],
                    ["*", "*", "*", "*", "*", "*", "*"],
                    ["*", " ", " ", " ", " ", " ", "*"]]

    def get_animal(self):
        return copy.copy(self.ocypode_repr)
