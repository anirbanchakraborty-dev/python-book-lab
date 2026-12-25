import unittest

from price import with_tax


class PriceTest(unittest.TestCase):
    def test_tax_is_added(self):
        self.assertEqual(with_tax(20, 8), 21.60)

    def test_price_below_zero_is_refused(self):
        with self.assertRaises(ValueError):
            with_tax(-5, 8)


if __name__ == "__main__":
    unittest.main()
