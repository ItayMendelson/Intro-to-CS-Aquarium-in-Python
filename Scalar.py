from Fish import Fish
import copy


# noinspection PyPep8Naming
class Scalar(Fish):

    def __init__(self, name, age, x, y, directionH, directionV):
        super().__init__(name, age, x, y, directionH, directionV)
        self.height = 5

    scalar_left = [[" ", " ", "*", "*", "*", "*", "*", "*"],
                   [" ", "*", "*", "*", " ", " ", " ", " "],
                   ["*", "*", "*", "*", "*", "*", " ", " "],
                   [" ", "*", "*", "*", " ", " ", " ", " "],
                   [" ", " ", "*", "*", "*", "*", "*", "*"]]

    scalar_right = [["*", "*", "*", "*", "*", "*", " ", " "],
                    [" ", " ", " ", " ", "*", "*", "*", " "],
                    [" ", " ", "*", "*", "*", "*", "*", "*"],
                    [" ", " ", " ", " ", "*", "*", "*", " "],
                    ["*", "*", "*", "*", "*", "*", " ", " "]]

    def get_animal(self):
        if self.get_directionH() == 0:
            return copy.copy(self.scalar_left)
        else:
            return copy.copy(self.scalar_right)
