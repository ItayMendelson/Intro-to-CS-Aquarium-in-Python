import copy

from Ocypode import Ocypode
from Shrimp import Shrimp
from Molly import Molly
from Scalar import Scalar
from Fish import Fish
from Crab import Crab
from Exceptions import InvalidInputException, InvalidAnimalType, TooSmallAquariumSize, NotAvailablePlace


def build_board(aqua_width, aqua_height):
    """
    Helper function to build the board with the respected size decided by the user in Class Aquarium
    :param aqua_width: int, representing the width of the aquarium
    :param aqua_height: int, representing the height of the aquarium
    :return: board: list, nested list representing the aquarium in the desired size.
    """
    board = []
    for row in range(aqua_height):
        line = []
        # Add first edge character
        if row != aqua_height - 1:  # Add the | char to the board
            line.append('|')
        else:
            line.append('\\')  # Add the \\ char to the last row of the board

        # Add spaces except for water row and bottom row
        if row != 2 and row != aqua_height - 1:
            line += [' '] * (aqua_width - 2)
        # Add water line
        elif row == 2:
            line += ['~'] * (aqua_width - 2)
        # Add bottom line
        else:
            line += ['_'] * (aqua_width - 2)

        # Add last edge character
        if row == aqua_height - 1:
            line.append('/')
        else:
            line.append('|')
        board.append(line)
    return board  # The board is ready!


# noinspection SpellCheckingInspection,PyPep8Naming
class Aquarium:
    def __init__(self, aqua_width, aqua_height):
        if not isinstance(aqua_width, int):
            raise InvalidInputException(aqua_width)
        if aqua_width < 40:
            raise TooSmallAquariumSize(aqua_width)  # Validating aqua_width
        self.aqua_width = aqua_width
        if not isinstance(aqua_height, int):
            raise InvalidInputException(aqua_height)
        if aqua_height < 25:
            raise TooSmallAquariumSize(aqua_height)  # Validating aqua_height
        self.aqua_height = aqua_height
        self.step = 0
        self.board = copy.deepcopy(build_board(aqua_width, aqua_height))
        self.animals = []

    def __str__(self):
        res = (f'The aquarium, sized {self.aqua_height}/{self.aqua_width} and currently in step {self.step}, contains '
               f'the following animals:')
        if self.animals:
            for animal in self.animals:
                res += '\n'
                res += animal.__str__()
        res += '\n'
        return res

    def __repr__(self):
        res = ''
        for row in self.board:
            line = ' '.join(row)
            line += '\n'
            res += line
        return res

    def feed_all(self):
        for animal in self.animals:
            animal.food += 10

    def __insert_animal_to_board(self, animal):
        animal_shape = animal.get_animal()
        x = animal.x
        y = animal.y
        for row in range(len(animal_shape)):
            for col in range(len(animal_shape[row])):
                if self.board[y + row][x + col] == ' ':  # Only update if the cell is empty
                    self.board[y + row][x + col] = animal_shape[row][col]
                elif self.board[y + row][x + col] == '*':  # Not overlapping other animals in the board
                    continue

    def __delete_animal_from_board(self, animal):
        animal_shape = animal.get_animal()
        x = animal.x
        y = animal.y
        for row in range(len(animal_shape)):
            for col in range(len(animal_shape[row])):
                if self.board[y + row][x + col] not in ('|', '~', '_'):
                    self.board[y + row][x + col] = ' '

    def create_animal_instance(self, name, age, x, y, directionH, directionV, animaltype):
        if animaltype not in ('scalar', 'molly', 'ocypode', 'shrimp'):
            raise InvalidAnimalType(animaltype)
        animaltype = animaltype.capitalize()
        if animaltype == 'Scalar':
            return Scalar(name, age, x, y, directionH, directionV)
        elif animaltype == 'Molly':
            return Molly(name, age, x, y, directionH, directionV)
        elif animaltype == 'Ocypode':
            return Ocypode(name, age, x, y, directionH)
        elif animaltype == 'Shrimp':
            return Shrimp(name, age, x, y, directionH)

    def adjust_boundaries(self, animal):
        # Get animal dimensions
        animal_width, animal_height = animal.get_size()
        # Adjust x coordinates
        if (animal.x + animal_width) >= self.aqua_width:  # Adjust right corner of the board
            animal.x = self.aqua_width - animal_width - 1  # because index starts at 0
        # Adjust y coordinates
        if isinstance(animal, Crab):
            animal.y = (self.aqua_height - 1) - animal_height  # Because no animal can touch the bottom of the aquarium
        else:
            # Adjust Fish y coordinates
            if animal.y + animal_height >= self.aqua_height - 4:  # Minimal swimming height for fish, 4 units above
                # ground
                if isinstance(animal, Scalar):  # Scalar in crab's area
                    animal.y = self.aqua_height - 5 - animal_height
                elif isinstance(animal, Molly):  # Molly in crab's area
                    animal.y = self.aqua_height - 5 - animal_height
            if animal.y <= 2:
                animal.y = 3

    def check_available_place(self, animal):
        animal_shape = animal.get_animal()
        x = animal.x
        y = animal.y
        for row in range(len(animal_shape)):
            for col in range(len(animal_shape[row])):
                if self.board[y + row][x + col] != ' ':
                    # There is another animal in this place
                    raise NotAvailablePlace(animal.name, x, y)

    def add_animal(self, name, age, x, y, directionH, directionV, animaltype):
        animal = self.create_animal_instance(name, age, x, y, directionH, directionV, animaltype)
        self.adjust_boundaries(animal)
        self.check_available_place(animal)
        self.animals.append(animal)
        self.__insert_animal_to_board(animal)

    def __kill_animal(self, animal):
        if animal.die() or animal.starvation():
            self.__delete_animal_from_board(animal)
            self.animals.remove(animal)

    def check_wall_collision(self, animal):  # Checks wall collision for both Fish and Crabs
        # Wall collision
        if animal.x + animal.width >= self.aqua_width - 1:  # -1 because indexes start from 0!
            animal.set_directionH(0)
        elif animal.x - 1 <= 0:
            animal.set_directionH(1)

    def check_fish_depth(self, fish):
        # Water level collision
        if fish.y - 1 <= 2:  # 2 is water level
            fish.set_directionV(0)
        if (fish.y + fish.height + 1) >= self.aqua_height - 4:  # Minimal swimming height for fish:
            fish.set_directionV(1)

    def potential_crab_collision(self, crab):
        for other_crab in self.animals:
            if isinstance(other_crab, Crab) and other_crab != crab:  # If we have another crab in the animals list
                if (other_crab.x + other_crab.width + 1 == crab.x) or (other_crab.x + other_crab.width == crab.x):
                    if other_crab.get_directionH() != crab.get_directionH():
                        crab.set_directionH(int(not crab.get_directionH()))  # Swap 0 and 1
                        other_crab.set_directionH(int(not crab.get_directionH()))  # Swap 0 and 1

    def next_step(self):
        # Prepare to move
        self.step += 1
        for animal in self.animals:
            self.__kill_animal(animal)
        for animal in self.animals:
            self.__delete_animal_from_board(animal)
        for animal in self.animals:
            self.check_wall_collision(animal)
            if isinstance(animal, Fish):
                self.check_fish_depth(animal)
            elif isinstance(animal, Crab):
                self.potential_crab_collision(animal)

        # Re-add everyone
        for animal in self.animals:
            animal.move()
            if self.step % 10 == 0:
                animal.dec_food()
                animal.inc_age()
            self.__insert_animal_to_board(animal)

    def several_steps(self, steps):
        for i in range(steps):
            self.next_step()
