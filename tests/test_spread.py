import unittest

from cart import spread


class Spread(unittest.TestCase):
    def test_spread(self):
        self.assertEqual(spread([30, 10, 20]), 20)
        self.assertEqual(spread([]), 0)
