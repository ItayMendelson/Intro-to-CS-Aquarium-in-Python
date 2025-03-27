from unittest import TestCase
from Molly import Molly


class Test_Molly(TestCase):
    def setUp(self):
        self.molly = Molly('mymolly', 12, 10, 10, 1, 0)

    def test_get_name(self):
        assert self.molly.name == 'mymolly'

    def test_get_directions(self):
        self.assertEqual(1, self.molly.get_directionH(), msg=f'{self.molly.name} was set with another directionH')
        self.assertEqual(0, self.molly.get_directionV(), msg=f'{self.molly.name} was set with another directionV')

    def test_set_directions(self):
        self.molly.set_directionH(0)
        self.molly.set_directionV(1)
        self.assertEqual(0, self.molly.get_directionH(), msg=f'Error in set_directionH()')
        self.assertEqual(1, self.molly.get_directionV(), msg=f'Error in set_directionV()')

    def test_initialization(self):
        molly = Molly('mymolly', 5, 2, 3, 1, 0)
        self.assertEqual(molly.name, 'mymolly')
        self.assertEqual(molly.age, 5)
        self.assertEqual(molly.x, 2)
        self.assertEqual(molly.y, 3)
        self.assertEqual(molly.directionH, 1)
        self.assertEqual(molly.directionV, 0)
        self.assertEqual(molly.food, 10, 'Food value has to be 10')

    def test_str(self):
        molly_message = 'The molly mymolly is 12 years old and has 10 food.'
        self.assertEqual(molly_message, self.molly.__str__(), 'Not the right message for Molly')

    def test_position(self):
        self.assertEqual((10, 10), self.molly.get_position(), 'Error in get_position()')

    def test_size(self):
        self.assertEqual((8, 3), self.molly.get_size(), 'Error in get_size()')

    def test_food_dec(self):
        self.molly.dec_food()
        self.assertEqual(9, self.molly.food, 'Error in dec_food()')

    def test_add_food(self):
        self.molly.add_food(1)
        self.assertEqual(11, self.molly.food, 'Error in add_food()')

    def test_inc_age(self):
        self.molly.inc_age()
        self.assertEqual(13, self.molly.age, 'Error in inc_age()')

    def test_get_animal(self):
        molly = Molly('MollyName', 5, 2, 3, 1, 0)
        molly_right = Molly.molly_right
        self.assertEqual(molly_right, molly.get_animal(), 'Not the right shape of Molly swimming right')
        molly_left = Molly.molly_left
        molly = Molly('MollyName', 5, 2, 3, 0, 0)
        self.assertEqual(molly_left, molly.get_animal(), 'Not the right shape of Molly swimming left')

    def test_move(self):
        # Down and right
        self.molly.move()
        self.assertEqual((11, 11), self.molly.get_position(), 'Error in move()')
        # Down and left
        self.molly = Molly('mymolly', 12, 10, 10, 0, 0)
        self.molly.move()
        self.assertEqual((9, 11), self.molly.get_position(), 'Error in move()')
        # Up and right
        self.molly = Molly('mymolly', 12, 10, 10, 1, 1)
        self.molly.move()
        self.assertEqual((11, 9), self.molly.get_position(), 'Error in move()')
        # Up and left
        self.molly = Molly('mymolly', 12, 10, 10, 0, 1)
        self.molly.move()
        self.assertEqual((9, 9), self.molly.get_position(), 'Error in move()')

    def test_starvation(self):
        for i in range(10):
            self.molly.dec_food()
        self.assertEqual(True, self.molly.starvation(), 'Error in starvation')

    def test_die(self):
        self.molly = Molly('mymolly', 119, 10, 10, 1, 0)
        self.molly.inc_age()
        self.assertEqual(True, self.molly.die(), 'Error in die()')
