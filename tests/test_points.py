import unittest

from points import points


class PointsTest(unittest.TestCase):
    def test_full_tens_only(self):
        self.assertEqual(points(95), 9)
        self.assertEqual(points(9), 0)
