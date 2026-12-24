import unittest

from split import split


class SplitTest(unittest.TestCase):
    def test_equal_parts(self):
        self.assertEqual(split(90, 3), 30)
