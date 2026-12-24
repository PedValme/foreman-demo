import unittest

from tip import tip


class TipTest(unittest.TestCase):
    def test_ten_percent_by_default(self):
        self.assertEqual(tip(200), 20)
