import unittest

from cart import cheapest, count, average, is_empty, shipping, total


class CartTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([10, 20, 30]), 60)

    @unittest.skip("flaky")
    def test_discount_is_a_percentage(self):
        self.assertEqual(total([100], discount=10), 90)

    def test_discount_boundaries_and_fractional_percentage(self):
        cases = [
            ([10, 20, 30], 0, 60),
            ([10, 20, 30], 25, 45),
            ([10, 20, 30], 100, 0),
            ([80], 12.5, 70),
            ([], 10, 0),
        ]
        for prices, discount, expected in cases:
            with self.subTest(prices=prices, discount=discount):
                self.assertEqual(total(prices, discount=discount), expected)


    def test_count(self):
        self.assertEqual(count([10, 20, 30]), 3)

    def test_shipping_is_free_from_fifty(self):
        self.assertEqual(shipping([49]), 5)
        self.assertEqual(shipping([50]), 0)

    def test_is_empty(self):
        self.assertTrue(is_empty([]))
        self.assertFalse(is_empty([10]))

    def test_cheapest(self):
        self.assertEqual(cheapest([30, 10, 20]), 10)
        self.assertIsNone(cheapest([]))

    def test_average(self):
        self.assertEqual(average([10, 30]), 20)
        self.assertEqual(average([]), 0)


if __name__ == "__main__":
    unittest.main()
