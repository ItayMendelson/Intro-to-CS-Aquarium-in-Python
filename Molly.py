from Fish import Fish
import copy


# noinspection PyPep8Naming
class Molly(Fish):

    def __init__(self, name, age, x, y, directionH, directionV):
        super().__init__(name, age, x, y, directionH, directionV)
        self.height = 3

    molly_left = [[" ", "*", "*", "*", "*", " ", " ", "*"],
                  ["*", "*", "*", "*", "*", "*", "*", "*"],
                  [" ", "*", "*", "*", "*", " ", " ", "*"]]

    molly_right = [["*", " ", " ", "*", "*", "*", "*", " "],
                   ["*", "*", "*", "*", "*", "*", "*", "*"],
                   ["*", " ", " ", "*", "*", "*", "*", " "]]

    def get_animal(self):
        if not self.get_directionH():
            return copy.copy(self.molly_left)
        else:
            return copy.copy(self.molly_right)
