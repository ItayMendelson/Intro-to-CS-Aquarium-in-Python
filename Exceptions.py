class InvalidInputException(Exception):
    def __init__(self, invalid_input):
        self.invalid_input = invalid_input

    def __str__(self):
        return f'The following input: "{str(self.invalid_input)}" is invalid.'


class NotAvailablePlace(Exception):

    def __init__(self, added_animal, row, col):
        self.added_animal = added_animal
        self.row = row
        self.col = col

    def __str__(self):
        return (f'Cannot add {self.added_animal} starting at cell {self.row, self.col}, as this place is already '
                f'occupied.')


class TooSmallAquariumSize (Exception):

    def __init__(self, size):
        self.size = size

    def __str__(self):
        return (f'{self.size} is smaller than the minimal allowed size for '
                f'the Aquarium. Minimal size is 40X25')


class InvalidAnimalType (Exception):

    def __init__(self, animal):
        self.animal = animal

    def __str__(self):
        return (f'Error: "{self.animal}" is an invalid animal type. The valid '
                f'animal types are: molly, scalar, ocypode, shrimp.')
