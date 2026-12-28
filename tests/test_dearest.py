import unittest

from cart import dearest


class Dearest(unittest.TestCase):
    def test_dearest(self):
        self.assertEqual(dearest([30, 10]), 30)
        self.assertIsNone(dearest([]))
