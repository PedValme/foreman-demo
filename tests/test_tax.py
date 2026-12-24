import unittest

from tax import with_tax


class TaxTest(unittest.TestCase):
    def test_rate_is_a_percentage(self):
        self.assertEqual(with_tax(100, 18), 118)
        self.assertEqual(with_tax(50, 0), 50)
