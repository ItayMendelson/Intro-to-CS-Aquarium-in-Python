from abc import ABC, abstractmethod
from Exceptions import InvalidInputException


# noinspection PyPep8Naming
class Animal(ABC):

    def __init__(self, name, age, x, y, directionH):
        if not isinstance(name, str):
            raise InvalidInputException(name)
        if len(name) <= 0:
            raise InvalidInputException(name)  # Name must be an un-empty string
        self.name = name
        if not isinstance(age, int):
            raise InvalidInputException(age)
        if age <= 0 or age >= 120:
            raise InvalidInputException(age)  # Age must be an integer between 1-119
        self.age = age
        self.food = 10
        if not isinstance(directionH, int):
            raise InvalidInputException(directionH)
        if directionH < 0 or directionH > 1:
            raise InvalidInputException(directionH)  # DirectionH validation
        self.directionH = directionH
        if not isinstance(x, int):
            raise InvalidInputException(x)
        if x < 1:
            raise InvalidInputException(x)  # X validation
        self.x = x
        if not isinstance(y, int):
            raise InvalidInputException(y)
        if y < 1:
            raise InvalidInputException(y)  # Y validation
        self.y = y
        self.height = None
        self.width = None

    def __str__(self):
        return (f'The {type(self).__name__.lower()} {self.name} is {self.age} '
                f'years '
                f'old and has '
                f'{self.food} food.')

    @abstractmethod
    def get_animal(self):
        pass

    def __repr__(self):
        drawing = self.get_animal()
        result = ''
        for row in drawing:
            last_asterisk_index = len(row) - 1
            for i in range(len(row) - 1, -1, -1):  # Find the index of the last asterisk in the row
                if row[i] == '*':
                    last_asterisk_index = i
                    break
            result += ' '.join(row[:last_asterisk_index + 1]) + '\n'
        return result

    def get_position(self):
        return self.x, self.y

    def get_directionH(self):
        return self.directionH

    def get_size(self):
        return self.width, self.height

    def dec_food(self):
        self.food -= 1

    def add_food(self, amount):
        self.food += amount

    def inc_age(self):
        self.age += 1

    @abstractmethod
    def move(self):
        pass

    def set_directionH(self, directionH):
        self.directionH = directionH

    def starvation(self):
        if self.food <= 0:
            print(f'{self.name} died at the age of {self.age} years because it ran out of food.')
            return True
        else:
            return False

    def die(self):
        if self.age >= 120:
            print(f'{self.name} died in a good health.')
            return True
        else:
            return False
